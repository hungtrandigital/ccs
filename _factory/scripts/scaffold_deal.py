import argparse
import shutil
import sys
from pathlib import Path


def _copytree(src: Path, dst: Path) -> None:
    if dst.exists():
        raise RuntimeError(f"Destination already exists: {dst}")
    shutil.copytree(src, dst)


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(
        description="Create a new client/deal workspace by copying templates under clients/_template/."
    )
    parser.add_argument("--client", required=True, help="Client folder key (e.g., acme).")
    parser.add_argument("--deal", required=True, help="Deal folder name (e.g., 2026-01_bundle-3-contracts).")
    parser.add_argument(
        "--root",
        default=".",
        help="Repo root (default: current directory).",
    )
    args = parser.parse_args(argv)

    repo_root = Path(args.root).resolve()
    clients_dir = repo_root / "clients"
    template_dir = clients_dir / "_template"

    if not template_dir.exists():
        raise RuntimeError(f"Missing client template folder: {template_dir}")

    client_dir = clients_dir / args.client
    deals_dir = client_dir / "deals"
    deal_dir = deals_dir / args.deal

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
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main(sys.argv[1:]))
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        raise SystemExit(2)

