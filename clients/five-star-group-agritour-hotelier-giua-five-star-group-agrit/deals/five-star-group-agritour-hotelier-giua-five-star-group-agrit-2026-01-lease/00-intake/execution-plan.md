# Execution Plan

**Deal:** Melia Vung Tau - Hotel Management Bundle (TSA + HMA + PSA)  
**Client:** Five Star Group - Agritour (Chủ khách sạn)  
**Counterparty:** Melia Vietnam Company Limited  
**Plan date:** 2026-01-02  
**Review mode:** Stepwise comprehensive review  
**Deliverable language:** Vietnamese

---

## Scenario Flags

Based on `_factory/workflow/workflow-router.md`:

| Flag | Value | Routing Impact |
|------|-------|----------------|
| `documents_count` | 3 (TSA, HMA, PSA) | **Bundle workflow** (Scenario B) |
| `bundle_required` | Yes (hotel management package) | Doc prefixes: A/B/C, Issue IDs: A-001/B-001/C-001 |
| `languages` | [en], [en+vi], [en+vi] | **Bilingual** (Scenario C): add `terminologist` + `translation-qa` |
| `deliverable_type` | Full report (memo) | Vietnamese exec-summary + negotiation-asks |
| `deadline_urgency` | Low (pre-signing) | Full comprehensive review (no shortcuts) |
| `contract_types` | Hotel Management Bundle | Include: `commercial-pricing`, `tax-vn`, `operational-sla`, `dispute-arbitration` |
| `attachments_present` | Unknown (TBD) | Check during doc-mapper phase |
| `needs_redline` | Unknown (TBD) | Decide after legal risk review |
| `domain_focus` | ALL (pricing/tax, SLA/ops, dispute, data privacy, VN compliance) | Full specialist coverage |

---

## Plan (Ordered Steps)

### Step 1: Document Mapping ✅ (COMPLETED)
**Agent:** `converter` + `doc-mapper`  
**Input:** 3 DOCX files in `01-contracts/received/`  
**Output:** 3 Markdown files in `01-contracts/working/extract/`  
**Status:** ✅ Completed (all conversion quality gates passed)

**Next:** Generate clause structure map for each document

---

### Step 2: Generate Clause Structure Maps
**Agent:** `doc-mapper`  
**Input:** A/B/C Markdown extracts  
**Output:** Clause list + section structure for each doc  
**Done means:** Can cite clauses using `A §X`, `B §Y`, `C §Z`  
**Artifacts:**
- `02-review/clause-maps/A_TSA_structure.md`
- `02-review/clause-maps/B_HMA_structure.md`
- `02-review/clause-maps/C_PSA_structure.md`

---

### Step 3: Bilingual Pre-Check
**Agent:** `terminologist` + `translation-qa`  
**Input:** B_HMA, C_PSA (bilingual contracts)  
**Output:** Key term alignment table (EN ↔ VI)  
**Done means:** No scope/pricing mismatches between EN/VI versions  
**Artifacts:**
- Add findings to `02-review/issue-log.md` (prefix: B-TERM-xxx, C-TERM-xxx)
- Flag critical mismatches in `02-review/risk-register.md`

---

### Step 4: Clause-by-Clause Legal Review (Stepwise)
**Mode:** `_factory/mode/review.md`  
**Agents (run per clause):**
1. **Core agents (always):**
   - `proofreader`: spelling/clarity/ambiguity
   - `vn-law-compliance`: VN mandatory law screening
   - `legal-risk-reviewer`: company risk + severity
   - `clause-conflict-checker`: cross-clause conflicts

2. **Specialist agents (conditional):**
   - `commercial-pricing`: pricing/payment terms
   - `tax-vn`: tax obligations/withholding/invoicing
   - `data-privacy`: personal data/GDPR/PDPA compliance
   - `operational-sla`: SLA/service levels/acceptance criteria
   - `dispute-arbitration`: governing law/dispute forum/arbitration
   - `hpo`: hotel property operations (specific to hospitality contracts)

**Process:**
- Review one section/clause group per iteration
- Track progress in `02-review/clause-review-progress.md`
- Log clause-level findings in `02-review/issue-log.md` (with severity from `ssot/standards/severity-scale.md`)
- Log systemic risks in `02-review/risk-register.md`

**Done means:** All sections marked "Reviewed" in `clause-review-progress.md`

---

### Step 5: Bundle Cross-Check
**Agent:** `clause-conflict-checker` + `legal-risk-reviewer`  
**Input:** All 3 documents + accumulated findings  
**Output:** Bundle-level risk assessment  
**Check list:**
- ✓ Order of precedence (which doc governs conflicts)
- ✓ Definitions alignment across A/B/C (Services, Fees, Confidential Info, etc.)
- ✓ Term + termination alignment (contract duration, termination rights, survival clauses)
- ✓ Liability/indemnity alignment (caps, carve-outs, mutuality)
- ✓ Attachments/incorporation by reference (missing docs, scope gaps)

**Artifacts:**
- Add bundle findings to `02-review/risk-register.md` (link to relevant issue IDs)

---

### Step 6: QA Gatekeeper Check
**Agent:** `qa-gatekeeper`  
**Input:** All review artifacts  
**Gates (from `_factory/workflow/qa-gates.md`):**
1. Completeness: all clauses reviewed, no "TBD" placeholders
2. Traceability: every risk-register item links to issue-log entries
3. Severity consistency: critical/major issues have suggested fixes
4. Language policy: Vietnamese deliverables ready

**Done means:** QA gates pass (or open questions documented if blocking)

---

### Step 7: Build Deliverables
**Mode:** `_factory/mode/summary.md`  
**Agent:** `orchestrator`  
**Output (Vietnamese):**
- `04-output/exec-summary.vi.md` (tóm tắt tổng quan cho ban giám đốc)
- `04-output/negotiation-asks.md` (yêu cầu đàm phán ưu tiên)
- `02-review/issue-log.vi.md` (bản dịch issue log sang tiếng Việt)

**Done means:** Deliverables ready for Five Star Group management review

---

## Agent Routing (Minimal Set)

### Core Agents (always run)
| Agent | Justification |
|-------|---------------|
| `orchestrator` | Enforce mode order, compile plan, QA gate status |
| `doc-mapper` | Generate clause structure for bundle traceability |
| `proofreader` | Spelling/clarity/ambiguity (stepwise default) |
| `vn-law-compliance` | VN mandatory-law screening (VN jurisdiction applies) |
| `legal-risk-reviewer` | Company risk assessment + issue-log entries |
| `clause-conflict-checker` | Cross-clause + bundle conflicts |

### Specialist Agents (conditional)
| Agent | Justification |
|-------|---------------|
| `terminologist` | Bilingual term alignment (HMA, PSA are EN+VI) |
| `translation-qa` | Verify EN ↔ VI consistency for pricing/scope |
| `commercial-pricing` | Hotel management fees, revenue sharing, cost structure |
| `tax-vn` | VAT, withholding tax, invoicing obligations (VN tax law) |
| `data-privacy` | Guest data handling, PDPA compliance |
| `operational-sla` | Service levels, acceptance criteria, performance standards |
| `dispute-arbitration` | Governing law, dispute forum, arbitration clauses |
| `hpo` | Hotel property operations expertise (hospitality-specific risks) |

### Advisory Agents (on demand)
| Agent | Justification |
|-------|---------------|
| `legal-book` | Citation-based verification if any clause flagged as illegal |
| `redline-drafter` | If client requests draft redlines after review |

---

## Artifacts (Must Populate Before Reporting)

### 00-intake/
- ✅ `deal-brief.md` (completed)
- ✅ `intake-checklist.md` (completed)
- ✅ `execution-plan.md` (this file)

### 01-contracts/
- ✅ `received/` (3 original DOCX files)
- ✅ `working/extract/` (3 converted Markdown files)

### 02-review/
- `clause-review-progress.md` (track stepwise review status)
- `issue-log.md` (clause-level findings with severity + suggested fixes)
- `issue-log.vi.md` (Vietnamese translation for client)
- `risk-register.md` (systemic/bundle risks)
- `open-questions.md` (blocking questions for client)
- `review-checklist.md` (domain-specific checklist)

### 04-output/
- `exec-summary.vi.md` (Vietnamese executive summary)
- `negotiation-asks.md` (priority negotiation points in Vietnamese)

---

## Language Policy

Per `_factory/workflow/language-policy.md`:

- **Artifacts (English):** `issue-log.md`, `risk-register.md`, `clause-review-progress.md`
- **Deliverables (Vietnamese):** `exec-summary.vi.md`, `negotiation-asks.md`, `issue-log.vi.md`
- **Clause text citations:** Follow signing language (TSA: EN-only; HMA/PSA: bilingual EN+VI)

---

## Next Mode

▶️ **Execute:** `_factory/mode/review.md`

Start with Step 2 (doc-mapper) to generate clause structure maps, then proceed to bilingual pre-check and stepwise clause review.

