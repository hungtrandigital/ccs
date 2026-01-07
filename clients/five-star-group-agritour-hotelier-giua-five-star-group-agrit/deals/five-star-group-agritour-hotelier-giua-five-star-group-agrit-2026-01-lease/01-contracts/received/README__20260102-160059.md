# Input Drop Folder

Put new contract files here to bootstrap a deal workspace.

## Quickstart

- Drop files into `clients/input/`
- Run: `python _factory/scripts/boost.py`

The script will scaffold `clients/<client>/deals/<deal-id>/` and move originals into `01-contracts/received/`.

## Notes

- Files starting with `_` or `.` are ignored.
- Processed copies are archived under `clients/input/_processed/`.

