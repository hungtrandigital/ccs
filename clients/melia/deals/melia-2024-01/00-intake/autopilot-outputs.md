# Autopilot Outputs (Intake/Init)

Generated after initial clarification. These outputs enable proceeding through the strict modes with explicit handoffs.

## 1) Scaffold Plan

✅ **Deal folder created**: `clients/melia/deals/melia-2024-01/`

**Folder structure:**
- `00-intake/` - Intake checklist, deal brief, workflow plan
- `01-contracts/received/` - **Place 3 contract files here** (pending)
- `01-contracts/working/` - Working documents and extracted Markdown
- `02-review/` - Issue log, risk register, clause progress, open questions
- `03-comments/` - Commented versions of contracts
- `04-output/` - Exec summary, negotiation asks
- `99-archive/` - Emails, screenshots, supporting docs

**Doc prefix scheme:**
- Document A: `A_` prefix
- Document B: `B_` prefix
- Document C: `C_` prefix

**Issue ID scheme:**
- `A-001`, `A-002`, ... (for Document A)
- `B-001`, `B-002`, ... (for Document B)
- `C-001`, `C-002`, ... (for Document C)

## 2) Plan (Sub-Agent Routing)

### Execution Steps (Ordered)

1. **Convert** (when files are ready)
   - Convert 3 files from `01-contracts/received/` → `01-contracts/working/extract/`
   - Agent: `converter` (via `_factory/mode/convert.md`)
   - Output: 3 Markdown files with A_, B_, C_ prefixes

2. **Document Mapping**
   - Agent: `doc-mapper`
   - Input: 3 extracted Markdown files
   - Output: Document structure, clause inventory, cross-references
   - Update: `02-review/clause-review-progress.md` (initial structure)

3. **Core Legal Review**
   - Agent: `legal-risk-reviewer`
   - Input: 3 extracted Markdown files
   - Focus: High-risk, comprehensive clause-level review
   - Output: Initial findings in `02-review/issue-log.md` (with doc+clause refs)

4. **Bundle Cross-Check** (if bundle_required = yes)
   - Check: Order of precedence, definitions alignment, term/termination alignment, liability/indemnity alignment, attachments/incorporation
   - Output: Bundle items in `02-review/risk-register.md` with links to issue-log entries

5. **Specialist Routing** (as needed, based on contract content)
   - **Data/privacy/DPA**: `data-privacy` (if personal data processing)
   - **Pricing/tax**: `commercial-pricing`, `tax-vn` (if applicable)
   - **SLA/ops**: `operational-sla` (if service levels defined)
   - **Dispute/forum**: `dispute-arbitration` (if dispute clauses present)
   - **VN law compliance**: `vn-law-compliance` (if VN signals apply)
   - **Clause conflicts**: `clause-conflict-checker` (cross-clause consistency)
   - **Terminology/translation**: `terminologist`, `translation-qa` (if bilingual issues found)
   - **Proofreading**: `proofreader` (spelling/clarity)

6. **Stepwise Review** (default)
   - Mode: `_factory/mode/review.md`
   - One clause/section per iteration
   - Maintain: `02-review/clause-review-progress.md`
   - Do not produce final recommendation until coverage is complete

7. **QA Gate**
   - Agent: `qa-gatekeeper`
   - Check: Traceability, severity consistency, completeness
   - Output: QA gate status (Green/Amber/Red)

8. **Build Deliverables**
   - Assemble: `04-output/exec-summary.md` (diligence summary + recommendation)
   - Assemble: `04-output/negotiation-asks.md` (if applicable)
   - Ensure: All top asks tie back to issue-log entries

### Minimal Sub-Agent Set (Initial)

- `doc-mapper` (always)
- `legal-risk-reviewer` (always)
- `clause-conflict-checker` (bundle scenario)
- `qa-gatekeeper` (always, at end)

Additional specialists will be routed based on contract content discovered during review.

## 3) Convert Mapping (Pending Files)

**Status**: ⏳ **Files not yet placed** - user will place 3 contract files in `01-contracts/received/` later

**When files are ready**, conversion mapping will be:

**Input → Output:**
- `01-contracts/received/<file1>` → `01-contracts/working/extract/A_<file1>.md`
- `01-contracts/received/<file2>` → `01-contracts/working/extract/B_<file2>.md`
- `01-contracts/received/<file3>` → `01-contracts/working/extract/C_<file3>.md`

**Conversion command** (when files are ready):
```bash
# Example (adjust file names when files are placed):
python _factory/scripts/convert_to_md.py \
  --input "clients/melia/deals/melia-2024-01/01-contracts/received/<file1>" \
  --output "clients/melia/deals/melia-2024-01/01-contracts/working/extract/A_<file1>.md"

# Repeat for files 2 and 3 with B_ and C_ prefixes
```

**Or use Convert mode:**
- Run `_factory/mode/convert.md` after files are placed
- Specify input directory: `01-contracts/received/`
- Specify output directory: `01-contracts/working/extract/`
- Specify prefix scheme: A_, B_, C_

## Next Action

**User should:**
1. ✅ Place the 3 contract files in `clients/melia/deals/melia-2024-01/01-contracts/received/`
2. ⏳ Confirm remaining TBD items:
   - Bundle requirement (must sign together? yes/no)
   - Client legal name (full legal name of Melia)
   - Your company legal name + tax code (update `ssot/knowledge/company-profile.md`)
   - Deadline and audience
   - Non-negotiables (if any)
3. Then proceed to **Convert mode** (`_factory/mode/convert.md`) or run conversion script
4. After conversion, proceed to **Knowledge mode** (`_factory/mode/knowledge.md`), then **Review mode** (`_factory/mode/review.md`)

