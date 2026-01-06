import argparse
import re
import sys
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class CoverageRow:
    doc: str
    clause: str
    stage: str
    linked_issues: str


def _read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="ignore")


def _parse_progress(progress_path: Path) -> list[CoverageRow]:
    if not progress_path.exists():
        raise RuntimeError(f"Missing progress log: {progress_path}")
    text = _read_text(progress_path)
    lines = text.splitlines()
    in_table = False
    rows: list[CoverageRow] = []
    for line in lines:
        if line.strip().startswith("| Doc | Clause / Section |"):
            in_table = True
            continue
        if not in_table:
            continue
        if not line.strip().startswith("|"):
            if rows:
                break
            continue
        parts = [p.strip() for p in line.strip().strip("|").split("|")]
        if len(parts) < 6:
            continue
        if parts[0].lower() == "doc" or parts[0].startswith("---"):
            continue
        doc = parts[0]
        clause = parts[1]
        stage = parts[3]
        linked = parts[5]
        if not doc or not clause:
            continue
        rows.append(CoverageRow(doc=doc, clause=clause, stage=stage, linked_issues=linked))
    return rows


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description="Check progress coverage completeness (ignores clause content).")
    parser.add_argument("--deal", required=True, help="Path to deal folder.")
    args = parser.parse_args(argv)

    deal_dir = Path(args.deal).resolve()
    progress_path = deal_dir / "02-review" / "clause-review-progress.md"
    rows = _parse_progress(progress_path)

    stage_norm = lambda s: s.strip().lower()
    not_started = [r for r in rows if stage_norm(r.stage) in {"not started", "in progress", "reviewing", ""}]
    reviewed = [r for r in rows if stage_norm(r.stage) in {"review", "done"}]
    advised = [r for r in rows if stage_norm(r.stage) in {"advise", "advised"}]
    skipped = [r for r in rows if stage_norm(r.stage).startswith("skipped")]

    missing_links = []
    for r in reviewed + advised:
        if not r.linked_issues or r.linked_issues.strip() in {"-", "n/a"}:
            missing_links.append(r)

    print(f"[Coverage] Deal: {deal_dir}", file=sys.stderr)
    print(f"- Total rows: {len(rows)}", file=sys.stderr)
    print(f"- Not started/in progress: {len(not_started)}", file=sys.stderr)
    print(f"- Review: {len(reviewed)}", file=sys.stderr)
    print(f"- Advise: {len(advised)}", file=sys.stderr)
    print(f"- Skipped: {len(skipped)}", file=sys.stderr)
    if missing_links:
        print(f"- Rows marked reviewed/advised but missing Linked issue IDs: {len(missing_links)}", file=sys.stderr)
        for r in missing_links[:20]:
            print(f"  - {r.doc}: {r.clause} (stage={r.stage})", file=sys.stderr)

    # Non-zero if any Not started remain.
    return 2 if not_started else 0


if __name__ == "__main__":
    try:
        raise SystemExit(main(sys.argv[1:]))
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        raise SystemExit(2)

