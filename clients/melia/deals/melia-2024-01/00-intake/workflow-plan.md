# Workflow Plan (Rule-based)

Generated from `_factory/workflow/workflow-router.md` based on scenario flags.

## Scenario Flags

- `documents_count`: **3**
- `bundle_required`: **yes** (confirmed - 3 contracts must be signed together)
- `languages`: **[en]** (official), some bilingual translations exist
- `deliverable_type`: **comment-only** (diligence-only)
- `deadline_urgency`: **high** (ASAP - confirmed)
- `contract_types`: **unknown** (to be determined after file review)
- `attachments_present`: **unknown** (to be determined after file review)
- `needs_redline`: **no** (diligence-only, comment-only deliverable)
- `domain_focus`: **comprehensive** (high risk + diligence-only suggests full review)

## Folder Plan

- Deal folder: `clients/melia/deals/melia-2024-01/`
- Originals placement: `01-contracts/received/` (user will place 3 files here)
- Extracted/converted placement: `01-contracts/working/extract/` (after conversion)
- Working documents: `01-contracts/working/` (for doc mapper outputs)

## Traceability Scheme

- Doc prefixes: **A_**, **B_**, **C_** (for the 3 documents)
- Issue IDs: **A-001**, **A-002**, ... / **B-001**, **B-002**, ... / **C-001**, **C-002**, ...
- Alternative: Use a "Doc" column in `issue-log.md` if preferred

## Execution Steps (Ordered)

### Step 1: Scaffold (if not already done)
- ✅ Deal folder created: `clients/melia/deals/melia-2024-01/`
- ⏳ User to place 3 contract files in `01-contracts/received/`

### Step 2: Convert (when files are ready)
- Convert 3 files from `01-contracts/received/` → `01-contracts/working/extract/`
- Use `_factory/scripts/convert_to_md.py` (or `_factory/mode/convert.md`)
- Output: 3 Markdown files (A_, B_, C_ prefixes)

### Step 3: Document Mapping
- Run `doc-mapper` agent on all 3 documents
- Output: Document structure, clause inventory, cross-references
- Update: `02-review/clause-review-progress.md` (initial structure)

### Step 4: Core Legal Review (Two-Pass Approach - High Urgency)
- **Pass 1 (Fast)**: Critical/Major sweep + top asks + open questions
  - Focus on highest-risk clauses first (liability, indemnity, termination, dispute, governing law, pricing)
  - Output: Top risks in `02-review/risk-register.md` + top asks in `04-output/negotiation-asks.md` + open questions
- **Pass 2 (If time permits)**: Full clause-level logging for high-impact sections
  - Expand coverage to all clauses with issues
  - Output: Complete findings in `02-review/issue-log.md` (with doc+clause refs)
- **Traceability requirement**: Every top ask must tie to at least one issue-log entry

### Step 5: Bundle Cross-Check (if bundle_required = yes)
- Order of precedence / conflict clause (which document governs)
- Definitions alignment across docs (Services/Deliverables/Fees/Confidential Info/Personal Data)
- Term + termination alignment (what survives, what happens if one doc terminates)
- Liability/indemnity alignment (cap scope, carve-outs, mutuality)
- Attachments/incorporation by reference (what is included, what is missing)
- Output: Bundle items in `02-review/risk-register.md` with links to issue-log entries

### Step 6: Specialist Routing (as needed)
Based on contract content, route to:
- **Data/privacy/DPA**: `data-privacy` agent (if personal data processing)
- **Pricing/tax**: `commercial-pricing`, `tax-vn` agents (if applicable)
- **SLA/ops**: `operational-sla` agent (if service levels defined)
- **Dispute/forum**: `dispute-arbitration` agent (if dispute clauses present)
- **VN law compliance**: `vn-law-compliance` agent (if VN signals apply)
- **Clause conflicts**: `clause-conflict-checker` agent (cross-clause consistency)
- **Terminology/translation**: `terminologist`, `translation-qa` agents (if bilingual issues found)
- **Proofreading**: `proofreader` agent (spelling/clarity)

### Step 7: Stepwise Review (default)
- Use `_factory/mode/review.md` (one main clause row per iteration)
- Maintain `02-review/clause-review-progress.md`
- Do not produce final recommendation until coverage is complete (or scope explicitly limited)

### Step 8: QA Gate
- Run `qa-gatekeeper` agent per `_factory/workflow/qa-gates.md`
- Check: traceability, severity consistency, completeness
- Output: QA gate status (Green/Amber/Red)

### Step 9: Summary Deliverables
- Run `_factory/mode/summary.md` to assemble `04-output/exec-summary.md` and `04-output/negotiation-asks.md`.
- Ensure all top asks tie back to issue-log entries and include QA gate status.

## "Done Means"

The following files must be populated before deliverable is considered complete:

- ✅ `00-intake/intake-checklist.md` (this step)
- ✅ `00-intake/deal-brief.md` (this step)
- ⏳ `01-contracts/received/` (3 files - user to place)
- ⏳ `01-contracts/working/extract/` (3 converted MD files - after Step 2)
- ⏳ `02-review/issue-log.md` (clause-level findings with doc+clause refs + severity + fix)
- ⏳ `02-review/risk-register.md` (systemic/bundle decisions)
- ⏳ `02-review/clause-review-progress.md` (coverage tracking)
- ⏳ `02-review/open-questions.md` (if any blocking questions)
- ⏳ `02-review/review-checklist.md` (per `ssot/templates/review-checklist.md`)
- ⏳ `04-output/exec-summary.md` (diligence summary + recommendation)
- ⏳ `04-output/negotiation-asks.md` (if applicable)
- ⏳ QA gate status recorded

## Next Action

**User should:**
1. Place the 3 contract files in `clients/melia/deals/melia-2024-01/01-contracts/received/`
2. Confirm remaining TBD items (bundle requirement, company/client legal names, deadline, non-negotiables)
3. Then proceed to Convert mode (`_factory/mode/convert.md`) or run conversion script

