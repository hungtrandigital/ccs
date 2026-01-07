import argparse
import datetime as _dt
import json
import re
import shutil
import sys
import time
import unicodedata
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class BoostConfig:
    repo_root: Path
    input_dir: Path
    processed_dir: Path
    copy_inputs: bool
    poll_seconds: float
    bundle_window_seconds: float


@dataclass(frozen=True)
class ExtractedSignals:
    contract_title: str | None
    contract_type: str | None
    languages: list[str]
    party_a: str | None
    party_b: str | None
    tax_codes: dict[str, str]


def _now_local_stamp() -> str:
    return _dt.datetime.now().strftime("%Y%m%d-%H%M%S")


def _read_text_best_effort(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="ignore")


def _try_import(name: str):
    try:
        return __import__(name)
    except Exception:
        return None


def _extract_docx_text(path: Path) -> tuple[str, list[str]]:
    docx = _try_import("docx")
    if docx is None:
        raise RuntimeError(
            "Missing dependency `python-docx` for .docx extraction. Install with: pip install python-docx"
        )
    document = docx.Document(str(path))
    lines: list[str] = []
    for para in document.paragraphs:
        text = (para.text or "").strip()
        if text:
            lines.append(text)
    return "\n".join(lines), []


def _extract_pdf_text(path: Path) -> tuple[str, list[str]]:
    pypdf = _try_import("pypdf")
    if pypdf is None:
        raise RuntimeError(
            "Missing dependency `pypdf` for .pdf extraction. Install with: pip install pypdf"
        )

    reader = pypdf.PdfReader(str(path))
    parts: list[str] = []
    notes: list[str] = []
    for i, page in enumerate(reader.pages, start=1):
        try:
            text = (page.extract_text() or "").strip()
        except Exception as exc:
            notes.append(f"Failed to extract page {i}: {exc}")
            text = ""
        if text:
            parts.append(text)
    return "\n".join(parts), notes


def _extract_text_for_signals(path: Path) -> tuple[str | None, list[str]]:
    ext = path.suffix.lower()
    if ext in {".md", ".txt"}:
        return _read_text_best_effort(path), []
    if ext == ".docx":
        return _extract_docx_text(path)
    if ext == ".pdf":
        return _extract_pdf_text(path)
    return None, [f"Unsupported extension for content analysis: {ext}"]


def _strip_accents(value: str) -> str:
    return "".join(
        ch for ch in unicodedata.normalize("NFKD", value) if not unicodedata.combining(ch)
    )


def _slugify(value: str) -> str:
    value = _strip_accents(value).lower()
    value = re.sub(r"[^a-z0-9]+", "-", value).strip("-")
    value = re.sub(r"-{2,}", "-", value)
    value = value[:60].strip("-")
    return value or "client"


def _detect_languages(text: str) -> list[str]:
    has_vi = bool(
        re.search(r"[ăâđêôơưáàảãạíìỉĩịúùủũụýỳỷỹỵ]", text, re.IGNORECASE)
    )
    has_en = bool(re.search(r"\b(this\s+agreement|whereas|hereby)\b", text, re.IGNORECASE))
    langs: list[str] = []
    if has_en:
        langs.append("en")
    if has_vi:
        langs.append("vi")
    if not langs:
        langs.append("unknown")
    return langs


def _guess_contract_type(text: str, filename: str) -> str | None:
    hay = f"{filename}\n{text}".lower()
    candidates = [
        ("nda", [r"\bnda\b", r"non[- ]disclosure"]),
        ("msa", [r"\bmsa\b", r"master\s+services\s+agreement"]),
        ("sow", [r"\bsow\b", r"statement\s+of\s+work"]),
        ("dpa", [r"\bdpa\b", r"data\s+processing\s+agreement"]),
        ("lease", [r"\blease\b", r"lease\s+agreement"]),
        ("tsa", [r"\btsa\b", r"technical\s+services\s+agreement"]),
        ("psa", [r"\bpsa\b", r"project\s+services\s+agreement"]),
        ("hma", [r"\bhma\b", r"hotel\s+management\s+agreement"]),
        ("service-agreement", [r"\bservice\s+agreement\b"]),
    ]
    for label, patterns in candidates:
        for pat in patterns:
            if re.search(pat, hay, re.IGNORECASE):
                return label
    return None


def _first_nonempty_line(text: str) -> str | None:
    for line in text.splitlines():
        s = line.strip()
        if s and len(s) > 4:
            return s[:200]
    return None


def _extract_party_from_lines(lines: list[str], label_patterns: list[str]) -> str | None:
    for i, line in enumerate(lines):
        s = line.strip()
        if not s:
            continue
        for lp in label_patterns:
            m = re.search(lp, s, re.IGNORECASE)
            if not m:
                continue
            rest = s[m.end() :].strip(" :-–—\t")
            if rest and len(rest) >= 4:
                return rest[:240]
            for j in range(i + 1, min(i + 4, len(lines))):
                nxt = lines[j].strip()
                if nxt and len(nxt) >= 4:
                    return nxt[:240]
    return None


def _extract_tax_codes(lines: list[str]) -> dict[str, str]:
    out: dict[str, str] = {}
    keys = [
        ("tax_code", r"\b(tax\s*code|tin)\b"),
        ("mst", r"\b(mã\s*số\s*thuế|mst)\b"),
    ]
    for line in lines:
        s = line.strip()
        if not s:
            continue
        digits = re.findall(r"\b\d{10,14}\b", s)
        if not digits:
            continue
        for key, pat in keys:
            if re.search(pat, s, re.IGNORECASE):
                out[key] = digits[0]
    return out


def extract_signals(text: str, filename: str) -> ExtractedSignals:
    lines = [ln.strip() for ln in text.splitlines() if ln.strip()]
    party_a = _extract_party_from_lines(
        lines, [r"^(party\s*a)\b", r"^(bên\s*a)\b", r"^(ben\s*a)\b"]
    )
    party_b = _extract_party_from_lines(
        lines, [r"^(party\s*b)\b", r"^(bên\s*b)\b", r"^(ben\s*b)\b"]
    )

    if not party_a or not party_b:
        between = re.search(
            r"\bbetween\s+(?P<a>.+?)\s+and\s+(?P<b>.+?)(?:\(|\n|,|;)",
            text,
            re.IGNORECASE | re.DOTALL,
        )
        if between:
            a = " ".join(between.group("a").split())
            b = " ".join(between.group("b").split())
            party_a = party_a or a[:240]
            party_b = party_b or b[:240]

    return ExtractedSignals(
        contract_title=_first_nonempty_line(text),
        contract_type=_guess_contract_type(text=text, filename=filename),
        languages=_detect_languages(text),
        party_a=party_a,
        party_b=party_b,
        tax_codes=_extract_tax_codes(lines),
    )


def _parse_company_profile(repo_root: Path) -> dict[str, str]:
    path = repo_root / "ssot" / "knowledge" / "company-profile.md"
    if not path.exists():
        return {}
    text = _read_text_best_effort(path)
    out: dict[str, str] = {}
    for line in text.splitlines():
        s = line.strip()
        if s.lower().startswith("- legal name:"):
            out["legal_name"] = s.split(":", 1)[1].strip()
        elif s.lower().startswith("- tax code:"):
            out["tax_code"] = s.split(":", 1)[1].strip()
    return out


def _pick_client_name(signals: ExtractedSignals, company_profile: dict[str, str]) -> str | None:
    parties = [p for p in [signals.party_a, signals.party_b] if p]
    if not parties:
        return None

    my_legal = (company_profile.get("legal_name") or "").strip()
    my_tax = (company_profile.get("tax_code") or "").strip()

    def _matches_me(party: str) -> bool:
        if my_tax and my_tax in party:
            return True
        if my_legal and len(my_legal) > 6:
            mine = _strip_accents(my_legal).lower()
            theirs = _strip_accents(party).lower()
            if mine[:12] and mine[:12] in theirs:
                return True
        return False

    if len(parties) == 2 and (_matches_me(parties[0]) ^ _matches_me(parties[1])):
        return parties[1] if _matches_me(parties[0]) else parties[0]

    return parties[0]


def _unique_deal_id(base: str, deals_dir: Path) -> str:
    if not (deals_dir / base).exists():
        return base
    for i in range(2, 100):
        candidate = f"{base}-{i:02d}"
        if not (deals_dir / candidate).exists():
            return candidate
    raise RuntimeError(f"Could not find a unique deal id for base: {base}")


def _copytree(src: Path, dst: Path) -> None:
    if dst.exists():
        raise RuntimeError(f"Destination already exists: {dst}")
    shutil.copytree(src, dst)


def _scaffold_deal(repo_root: Path, client_key: str, deal_id: str) -> Path:
    clients_dir = repo_root / "clients"
    template_dir = clients_dir / "_template"
    if not template_dir.exists():
        raise RuntimeError(f"Missing client template folder: {template_dir}")

    client_dir = clients_dir / client_key
    deals_dir = client_dir / "deals"
    deal_dir = deals_dir / deal_id

    client_dir.mkdir(parents=True, exist_ok=True)
    deals_dir.mkdir(parents=True, exist_ok=True)

    summary_src = template_dir / "summary.md"
    summary_dst = client_dir / "summary.md"
    if summary_src.exists() and not summary_dst.exists():
        shutil.copy2(summary_src, summary_dst)

    deal_template_src = template_dir / "deals" / "_template"
    if not deal_template_src.exists():
        raise RuntimeError(f"Missing deal template folder: {deal_template_src}")

    _copytree(deal_template_src, deal_dir)
    return deal_dir


def _update_client_summary(
    client_summary_path: Path, client_key: str, client_legal_name: str | None
) -> None:
    if not client_summary_path.exists():
        return
    text = _read_text_best_effort(client_summary_path)
    out: list[str] = []
    for line in text.splitlines():
        if line.startswith("# Client Summary -"):
            out.append(f"# Client Summary - `{client_key}`")
            continue
        if client_legal_name and line.strip().startswith("- Client legal name:"):
            out.append(f"- Client legal name: {client_legal_name}")
            continue
        out.append(line)
    client_summary_path.write_text(
        "\n".join(out).rstrip() + "\n", encoding="utf-8", errors="strict"
    )


def _update_deal_brief(
    deal_brief_path: Path,
    deal_name: str,
    client_name: str | None,
    counterparty: str | None,
    contract_type: str | None,
    languages: list[str],
) -> None:
    if not deal_brief_path.exists():
        return
    text = _read_text_best_effort(deal_brief_path)
    langs = "/".join([l for l in languages if l != "unknown"]) or "unknown"
    is_bilingual = "Yes" if set(languages) >= {"en", "vi"} else "No"

    out: list[str] = []
    for line in text.splitlines():
        s = line.strip()
        if s.startswith("- Deal name:"):
            out.append(f"- Deal name: {deal_name}")
        elif s.startswith("- Client:") and client_name:
            out.append(f"- Client: {client_name}")
        elif s.startswith("- Counterparty:") and counterparty:
            out.append(f"- Counterparty: {counterparty}")
        elif s.startswith("- Contract type") and contract_type:
            out.append(f"- Contract type (MSA/NDA/SOW/Lease/etc): {contract_type}")
        elif s.startswith("- Languages"):
            out.append(f"- Languages (en/vi/…): {langs}")
        elif s.startswith("- Is bilingual"):
            out.append(f"- Is bilingual: {is_bilingual}")
        else:
            out.append(line)
    deal_brief_path.write_text(
        "\n".join(out).rstrip() + "\n", encoding="utf-8", errors="strict"
    )


def _append_ssot_candidate_update(
    repo_root: Path,
    source_files: list[Path],
    signals: ExtractedSignals,
    company_profile: dict[str, str],
) -> None:
    ssot_path = repo_root / "ssot" / "knowledge" / "company-profile.md"
    if not ssot_path.exists():
        return
    if not (signals.party_a or signals.party_b or signals.tax_codes):
        return
    stamp = _dt.datetime.now().isoformat(timespec="seconds")
    srcs = ", ".join(f"`{p.as_posix()}`" for p in source_files)

    block = [
        "",
        "## Pending updates (auto-extracted)",
        "",
        f"- Timestamp (local): {stamp}",
        f"- Sources: {srcs}",
    ]
    if signals.party_a:
        block.append(f"- Party A: {signals.party_a}")
    if signals.party_b:
        block.append(f"- Party B: {signals.party_b}")
    if signals.tax_codes:
        for k, v in signals.tax_codes.items():
            block.append(f"- Detected {k}: {v}")
    if company_profile.get("legal_name") or company_profile.get("tax_code"):
        block.append(f"- Current SSOT legal name: {company_profile.get('legal_name','')}")
        block.append(f"- Current SSOT tax code: {company_profile.get('tax_code','')}")

    existing = _read_text_best_effort(ssot_path).rstrip()
    ssot_path.write_text(
        existing + "\n" + "\n".join(block).rstrip() + "\n",
        encoding="utf-8",
        errors="strict",
    )


def _write_boost_report(
    deal_dir: Path,
    input_files: list[Path],
    signals: ExtractedSignals,
    notes: list[str],
    client_key: str,
    deal_id: str,
) -> None:
    report_path = deal_dir / "00-intake" / "boost-report.md"
    rels = [p.as_posix() for p in input_files]
    lines = [
        "# Boost Report",
        "",
        f"- Deal: `clients/{client_key}/deals/{deal_id}/`",
        "- Inputs:",
    ]
    lines.extend([f"  - `{p}`" for p in rels])
    lines.append("")
    lines.append("## Extracted signals (best-effort)")
    if signals.contract_title:
        lines.append(f"- Title (first non-empty line): {signals.contract_title}")
    if signals.contract_type:
        lines.append(f"- Contract type (guess): {signals.contract_type}")
    lines.append(f"- Languages (guess): {', '.join(signals.languages)}")
    if signals.party_a:
        lines.append(f"- Party A: {signals.party_a}")
    if signals.party_b:
        lines.append(f"- Party B: {signals.party_b}")
    if signals.tax_codes:
        for k, v in signals.tax_codes.items():
            lines.append(f"- {k}: {v}")
    if notes:
        lines.append("")
        lines.append("## Notes")
        lines.extend([f"- {n}" for n in notes])
    report_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8", errors="strict")


def _place_inputs(
    input_files: list[Path], received_dir: Path, processed_dir: Path, copy_inputs: bool
) -> tuple[list[Path], list[str]]:
    placed: list[Path] = []
    notes: list[str] = []
    received_dir.mkdir(parents=True, exist_ok=True)
    processed_dir.mkdir(parents=True, exist_ok=True)

    for p in input_files:
        dst = received_dir / p.name
        if dst.exists():
            dst = received_dir / f"{p.stem}__{_now_local_stamp()}{p.suffix}"
        if copy_inputs:
            shutil.copy2(p, dst)
        else:
            shutil.move(str(p), str(dst))
        placed.append(dst)

        archive_target = processed_dir / p.name
        if archive_target.exists():
            archive_target = processed_dir / f"{p.stem}__{_now_local_stamp()}{p.suffix}"
        shutil.copy2(dst, archive_target)
        notes.append(f"Placed `{dst.as_posix()}`")
    return placed, notes


def _list_ready_files(input_dir: Path) -> list[Path]:
    if not input_dir.exists():
        return []
    out: list[Path] = []
    for p in sorted(input_dir.iterdir()):
        if p.is_dir():
            continue
        if p.name.startswith(".") or p.name.startswith("_"):
            continue
        out.append(p)
    return out


def _load_state(path: Path) -> dict:
    if not path.exists():
        return {"processed": []}
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return {"processed": []}


def _save_state(path: Path, state: dict) -> None:
    path.write_text(
        json.dumps(state, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
        errors="strict",
    )


def _fingerprint(path: Path) -> str:
    st = path.stat()
    return f"{path.name}:{st.st_size}:{st.st_mtime_ns}"


def _process_batch(cfg: BoostConfig, input_files: list[Path]) -> Path:
    company_profile = _parse_company_profile(cfg.repo_root)

    signals_notes: list[str] = []
    first_text: str | None = None
    for f in input_files:
        text, notes = _extract_text_for_signals(f)
        signals_notes.extend([f"{f.name}: {n}" for n in notes])
        if text and first_text is None:
            first_text = text

    if not (first_text or "").strip():
        signals = ExtractedSignals(
            contract_title=None,
            contract_type=None,
            languages=["unknown"],
            party_a=None,
            party_b=None,
            tax_codes={},
        )
    else:
        signals = extract_signals(text=first_text or "", filename=input_files[0].name)

    client_name = _pick_client_name(signals=signals, company_profile=company_profile)
    client_key = _slugify(client_name or input_files[0].stem)

    deals_dir = cfg.repo_root / "clients" / client_key / "deals"
    month = _dt.datetime.now().strftime("%Y-%m")
    base = f"{client_key}-{month}"
    if signals.contract_type:
        base = f"{base}-{signals.contract_type}"
    deal_id = _unique_deal_id(base, deals_dir)

    deal_dir = _scaffold_deal(cfg.repo_root, client_key=client_key, deal_id=deal_id)
    received_dir = deal_dir / "01-contracts" / "received"

    batch_processed_dir = cfg.processed_dir / f"{_now_local_stamp()}_{client_key}_{deal_id}"
    placed_files, placement_notes = _place_inputs(
        input_files=input_files,
        received_dir=received_dir,
        processed_dir=batch_processed_dir,
        copy_inputs=cfg.copy_inputs,
    )

    _update_client_summary(
        client_summary_path=cfg.repo_root / "clients" / client_key / "summary.md",
        client_key=client_key,
        client_legal_name=client_name,
    )

    deal_name = deal_id
    counterparty = client_name
    client_for_brief = company_profile.get("legal_name") or None
    _update_deal_brief(
        deal_brief_path=deal_dir / "00-intake" / "deal-brief.md",
        deal_name=deal_name,
        client_name=client_for_brief,
        counterparty=counterparty,
        contract_type=signals.contract_type,
        languages=signals.languages,
    )

    _write_boost_report(
        deal_dir=deal_dir,
        input_files=placed_files,
        signals=signals,
        notes=signals_notes + placement_notes,
        client_key=client_key,
        deal_id=deal_id,
    )
    _append_ssot_candidate_update(
        repo_root=cfg.repo_root,
        source_files=placed_files,
        signals=signals,
        company_profile=company_profile,
    )

    return deal_dir


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(
        description="Boost mode: drop a contract file into clients/input and auto-scaffold a deal workspace."
    )
    parser.add_argument("--root", default=".", help="Repo root (default: current directory).")
    parser.add_argument("--input-dir", default="clients/input", help="Input drop folder (default: clients/input).")
    parser.add_argument(
        "--processed-dir",
        default="clients/input/_processed",
        help="Where to archive processed inputs (default: clients/input/_processed).",
    )
    parser.add_argument("--copy", action="store_true", help="Copy inputs instead of moving them out of clients/input.")
    parser.add_argument("--watch", action="store_true", help="Watch input folder and process new drops continuously.")
    parser.add_argument("--poll-seconds", type=float, default=2.0, help="Watch polling interval (seconds).")
    parser.add_argument(
        "--bundle-window-seconds",
        type=float,
        default=5.0,
        help="When watching, group files dropped within this window into one deal (seconds).",
    )
    args = parser.parse_args(argv)

    repo_root = Path(args.root).resolve()
    cfg = BoostConfig(
        repo_root=repo_root,
        input_dir=(repo_root / args.input_dir).resolve(),
        processed_dir=(repo_root / args.processed_dir).resolve(),
        copy_inputs=bool(args.copy),
        poll_seconds=float(args.poll_seconds),
        bundle_window_seconds=float(args.bundle_window_seconds),
    )

    cfg.input_dir.mkdir(parents=True, exist_ok=True)
    cfg.processed_dir.mkdir(parents=True, exist_ok=True)

    state_path = cfg.input_dir / ".boost-state.json"
    state = _load_state(state_path)
    processed: set[str] = set(state.get("processed", []))

    def _mark_processed(paths: list[Path]) -> None:
        for p in paths:
            try:
                processed.add(_fingerprint(p))
            except FileNotFoundError:
                processed.add(p.name)
        state["processed"] = sorted(processed)
        _save_state(state_path, state)

    if not args.watch:
        batch = [p for p in _list_ready_files(cfg.input_dir) if _fingerprint(p) not in processed]
        if not batch:
            print("No new inputs found in clients/input/.", file=sys.stderr)
            return 0
        deal_dir = _process_batch(cfg, batch)
        _mark_processed(batch)
        print(f"Created deal workspace: {deal_dir.as_posix()}")
        return 0

    pending: list[Path] = []
    opened_at: float | None = None
    print(f"Watching for inputs in: {cfg.input_dir.as_posix()}")
    while True:
        ready = [p for p in _list_ready_files(cfg.input_dir) if _fingerprint(p) not in processed]
        if ready:
            if opened_at is None:
                opened_at = time.time()
            for p in ready:
                if p not in pending:
                    pending.append(p)
        if (
            pending
            and opened_at is not None
            and (time.time() - opened_at) >= cfg.bundle_window_seconds
        ):
            deal_dir = _process_batch(cfg, list(pending))
            _mark_processed(list(pending))
            print(f"Created deal workspace: {deal_dir.as_posix()}")
            pending = []
            opened_at = None
        time.sleep(cfg.poll_seconds)


if __name__ == "__main__":
    try:
        raise SystemExit(main(sys.argv[1:]))
    except KeyboardInterrupt:
        raise SystemExit(130)
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        raise SystemExit(2)
