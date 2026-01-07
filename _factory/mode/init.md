# Mode: Init (Workspace setup)

Goal: ensure a deal workspace exists with correct folder structure and traceability scheme.

This is Step 2 in the strict workflow (`_factory/workflow/usage-guide.md`).

## Do

1) Choose the deal folder:

- `clients/<client>/deals/<deal-id>/`

2) Create the workspace from templates (preferred):

- `python _factory/scripts/scaffold_deal.py --client <client-key> --deal <deal-id>`

3) Place inputs:

- Originals: `01-contracts/received/`
- Extracted snapshots: `01-contracts/working/extract/`

## Optional shortcut

If the user already dropped files into `clients/input/`, they may run:

- `python _factory/scripts/boost.py`

## Hard rules

- Do not start review/drafting here.
- End with exactly one line: `Next mode: _factory/mode/convert.md`

Next mode: `_factory/mode/convert.md`

