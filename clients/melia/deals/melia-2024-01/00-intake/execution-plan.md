# Execution Plan

Generated from `_factory/mode/intake.md` using `_factory/workflow/workflow-router.md`.

## Scenario Flags (for Routing)

| Flag | Value | Notes |
|------|-------|-------|
| `documents_count` | **many** (3) | Bundle scenario |
| `bundle_required` | **yes** | Confirmed - 3 contracts must be signed together |
| `languages` | **[en]** (official), partial bilingual | HMA and PSA contain bilingual translations, but official signing is English |
| `deliverable_type` | **comment-only** | Diligence-only for internal review |
| `deadline_urgency` | **high** | ASAP deadline requires two-pass approach |
| `attachments_present` | **unknown** | To be determined during review |
| `needs_redline` | **no** | Comment-only deliverable (diligence-only) |
| `domain_focus` | **comprehensive** | Pricing/tax, data/privacy, SLA/ops, dispute/arbitration, IP, VN law compliance |
| `contract_types` | **TSA, HMA, PSA** | Technical Services Agreement, Hotel Management Agreement, Provider Services Agreement |

## Plan (Ordered Steps with "Done Means")

### Step 1: Document Mapping and Structure Analysis
**Agent**: `doc-mapper`  
**Inputs**: 
- `01-contracts/working/extract/A_TSA_Melia_Vung_Tau_03Oct2025_Eng.md`
- `01-contracts/working/extract/B_HMA_Melia_Vung_Tau_13Nov2025_V1_ENG-VN.md`
- `01-contracts/working/extract/C_PSA_Melia_Vung_Tau_13Nov2025_V1_ENG-VN.md`

**Outputs**:
- Document structure map for all 3 documents
- Clause inventory with cross-references
- Gap analysis (missing sections, undefined terms)
- Initial bundle cross-check flags (precedence, definitions, term/termination, liability alignment)

**Artifacts to update**:
- `02-review/clause-review-progress.md` (structure populated, priority order confirmed)

**Done means**: All 3 documents mapped with clause boundaries identified; structure table complete; gaps/surprises documented.

---

### Step 2: Bundle Cross-Check (Early Flag)
**Agent**: `clause-conflict-checker` (bundle mode)  
**Inputs**: All 3 extracted documents + doc-mapper structure output

**Outputs**:
- Order of precedence / conflict clause analysis
- Definitions alignment check (Services/Deliverables/Fees/Confidential Info/Personal Data)
- Term + termination alignment check
- Liability/indemnity alignment check
- Attachments/incorporation by reference check

**Artifacts to update**:
- `02-review/risk-register.md` (bundle-level risks with initial entries)
- `02-review/open-questions.md` (if attachments missing or conflicts need resolution)

**Done means**: Bundle cross-check list completed; systemic risks logged in risk-register; open questions captured if blocking.

---

### Step 3: Two-Pass Clause Review (High Urgency Approach)

#### Pass 1: Critical/Major Sweep (Fast)
**Agent**: `legal-risk-reviewer` (priority mode)  
**Focus**: Critical/Major sections only (per `clause-review-progress.md` priority order)

**Sections to prioritize**:
- **Document A (TSA)**: Clause 8 (Fees), Clause 7 (Term), Clause 14.1-14.2 (Governing law/Dispute), Clause 13.4 (Indemnity)
- **Document B (HMA)**: Clause 19 (Fees), Clause 28-29 (Termination), Clause 31.14-31.15 (Governing law/Dispute), Clause 3.6 (Liability)
- **Document C (PSA)**: Fees, Termination, Governing law/Dispute, Liability sections

**Outputs**:
- Top 5-10 Critical/Major issues
- Initial risk register entries for systemic risks
- Top negotiation asks (P1/P2/P3)

**Artifacts to update**:
- `02-review/issue-log.md` (Critical/Major entries with doc+clause refs, severity, suggested fixes)
- `02-review/risk-register.md` (systemic risks expanded)
- `04-output/negotiation-asks.md` (top asks with priorities)

**Done means**: All Critical/Major sections reviewed; top risks and top asks surfaced; traceability established (every top ask links to issue-log entry).

#### Pass 2: Full Clause-Level Logging (If Time Permits)
**Agent**: `legal-risk-reviewer` (full coverage mode)  
**Focus**: Expand to all remaining clauses with issues

**Outputs**:
- Complete clause-level findings
- Minor issues logged

**Artifacts to update**:
- `02-review/issue-log.md` (expanded with all findings)
- `02-review/clause-review-progress.md` (status updated to "Done" for reviewed clauses)

**Done means**: All clauses reviewed or explicitly scoped; issue-log complete; clause-review-progress updated.

---

### Step 4: Stepwise Review Execution (Default)
**Mode**: `_factory/mode/review.md` (one main clause row per iteration)  
**Agents per clause iteration**:
1. `proofreader` (spelling/clarity/ambiguity)
2. `vn-law-compliance` (VN compliance screening when VN signals apply)
3. `legal-risk-reviewer` (company risk + issue-log ready)
4. `clause-conflict-checker` (cross-clause conflicts within document)

**Artifacts to update**:
- `02-review/clause-review-progress.md` (status tracking per clause)
- `02-review/issue-log.md` (findings added per clause)

**Done means**: All priority clauses reviewed stepwise; progress log updated; no clause skipped without reason.

---

### Step 5: Specialist Reviews (Parallel Where Possible)

#### 5a. Vietnam Law Compliance Screening
**Agent**: `vn-law-compliance`  
**Trigger**: VN jurisdiction/governing law signals detected  
**Focus**: Mandatory-law conflicts, enforceability under VN law

**Outputs**:
- Compliance red flags with severity
- Verification questions for counsel

**Artifacts to update**:
- `02-review/issue-log.md` (Critical/Major compliance issues)
- `02-review/risk-register.md` (if systemic VN law risks)
- `02-review/open-questions.md` (verification questions)

**Done means**: VN law compliance screening complete; Critical issues flagged; verification needs documented.

#### 5b. Dispute Resolution and Governing Law
**Agent**: `dispute-arbitration`  
**Trigger**: Dispute/governing law clauses present in all 3 documents  
**Focus**: Enforceability, practicality, risk allocation

**Outputs**:
- Dispute mechanism analysis
- Enforceability signals
- Bundle conflicts (inconsistent dispute mechanisms across docs)

**Artifacts to update**:
- `02-review/issue-log.md` (dispute-related issues)
- `02-review/risk-register.md` (bundle conflict if dispute mechanisms differ)

**Done means**: All dispute clauses reviewed; enforceability assessed; bundle conflicts identified.

#### 5c. Tax and Commercial Pricing
**Agent**: `tax-vn`, `commercial-pricing`  
**Trigger**: Fees/payment/tax clauses present  
**Focus**: Vietnamese tax compliance, invoicing, withholding tax, pricing model

**Outputs**:
- Tax compliance issues
- Pricing model risks

**Artifacts to update**:
- `02-review/issue-log.md` (tax/pricing issues)
- `02-review/risk-register.md` (if systemic tax risks)

**Done means**: Tax and pricing review complete; compliance issues logged.

#### 5d. Data Privacy and Security
**Agent**: `data-privacy`  
**Trigger**: Personal data processing, data protection clauses present  
**Focus**: VN data protection law compliance, privacy obligations

**Outputs**:
- Data privacy compliance issues
- Security obligation gaps

**Artifacts to update**:
- `02-review/issue-log.md` (data privacy issues)
- `02-review/risk-register.md` (if systemic data privacy risks)

**Done means**: Data privacy review complete; compliance issues logged.

#### 5e. Bilingual Terminology and Translation QA
**Agent**: `terminologist`, `translation-qa`  
**Trigger**: HMA and PSA contain bilingual content  
**Focus**: Terminology alignment, translation accuracy, scope mismatches

**Outputs**:
- Terminology inconsistencies
- Translation accuracy issues
- Scope mismatches between EN/VI versions

**Artifacts to update**:
- `02-review/issue-log.md` (terminology/translation issues)
- `02-review/risk-register.md` (if systemic translation risks)

**Done means**: Bilingual review complete; terminology aligned; translation issues logged.

#### 5f. Cross-Clause Conflict Check (Within Documents)
**Agent**: `clause-conflict-checker`  
**Trigger**: Always (default for stepwise review)  
**Focus**: Conflicts between clauses/definitions within each document

**Outputs**:
- Direct conflicts (two obligations cannot both be true)
- Scope mismatches (defined term mismatch, carve-outs inconsistent)
- Priority/precedence conflicts

**Artifacts to update**:
- `02-review/issue-log.md` (conflict issues)
- `02-review/risk-register.md` (if systemic conflict patterns)

**Done means**: All within-document conflicts identified; resolution paths proposed.

---

### Step 6: Final Bundle Cross-Check (Before QA)
**Agent**: `clause-conflict-checker` (bundle mode) + manual review  
**Inputs**: Complete issue-log + risk-register + all 3 documents

**Focus**: Final verification of bundle alignment
- Order of precedence confirmed
- Definitions aligned across A/B/C
- Term + termination alignment verified
- Liability/indemnity alignment verified
- Attachments/incorporation by reference confirmed

**Artifacts to update**:
- `02-review/risk-register.md` (final bundle risks with links to issue IDs)
- `02-review/open-questions.md` (if any bundle conflicts remain unresolved)

**Done means**: Bundle cross-check complete; all alignment issues logged; risk-register updated with bundle-level entries.

---

### Step 7: QA Gatekeeper Check
**Agent**: `qa-gatekeeper`  
**Inputs**: All populated artifacts

**QA Checklist**:
1. Issue Log: Every entry has clause ref, severity, why, and suggested fix
2. Risk Register: Systemic/bundle risks captured; owner/decision path present
3. Exec Summary: Top risks and top asks match underlying logs
4. Negotiation Asks: Prioritized, actionable, includes fallbacks
5. Bundle checks: Precedence, term/termination alignment, liability/indemnity alignment, definitions alignment
6. Traceability: Every top ask ties to an issue-log entry

**Outputs**:
- QA gate status (Green/Amber/Red) with rationale
- Checklist report (Pass/Fail per artifact)
- Blockers (any Critical open items)
- Release recommendation

**Artifacts to update**:
- QA gate status recorded in `04-output/exec-summary.md`

**Done means**: QA gate complete; status recorded; blockers identified (if any); release recommendation provided.

---

### Step 8: Build Deliverables
**Mode**: `_factory/mode/summary.md`  
**Inputs**: Complete issue-log, risk-register, open-questions

**Outputs**:
- Executive summary (diligence summary + recommendation + QA gate status)
- Negotiation asks (prioritized with fallbacks)

**Artifacts to update**:
- `04-output/exec-summary.md` (final narrative with top risks, top asks, open questions, next steps, QA gate status)
- `04-output/negotiation-asks.md` (prioritized asks with clause refs and fallbacks)

**Done means**: All deliverables complete; exec summary includes QA gate status; negotiation asks prioritized and traceable.

---

## Agent Routing (Core + Specialists)

### Core Agents (Always Run)

| Agent | Justification | Output Location |
|-------|---------------|-----------------|
| `doc-mapper` | Map structure and cross-references across 3 documents; identify gaps | `02-review/clause-review-progress.md` |
| `legal-risk-reviewer` | Core legal risk analysis; populate issue-log with clause-level findings | `02-review/issue-log.md`, `02-review/risk-register.md`, `04-output/negotiation-asks.md` |
| `clause-conflict-checker` | Cross-clause consistency within documents + bundle cross-check | `02-review/issue-log.md`, `02-review/risk-register.md` |
| `proofreader` | Spelling/clarity/ambiguity per clause (stepwise default) | `02-review/issue-log.md` |
| `qa-gatekeeper` | Completeness/traceability check before deliverables | QA gate status in `04-output/exec-summary.md` |

### Specialist Agents (Conditional)

| Agent | Justification | Trigger | Output Location |
|-------|---------------|---------|-----------------|
| `vn-law-compliance` | VN jurisdiction/governing law signals apply; mandatory-law screening required | VN law/jurisdiction signals detected | `02-review/issue-log.md`, `02-review/risk-register.md` |
| `dispute-arbitration` | Dispute/governing law clauses present in all 3 documents; enforceability assessment needed | Dispute clauses detected | `02-review/issue-log.md`, `02-review/risk-register.md` |
| `tax-vn` | Fees/payment/tax clauses present; Vietnamese tax compliance required | Tax/payment clauses detected | `02-review/issue-log.md` |
| `commercial-pricing` | Pricing model and payment terms need commercial risk assessment | Pricing/payment clauses detected | `02-review/issue-log.md` |
| `data-privacy` | Personal data processing likely in hotel operations; VN data protection law compliance required | Data/privacy clauses detected | `02-review/issue-log.md`, `02-review/risk-register.md` |
| `terminologist` | HMA and PSA contain bilingual content; terminology alignment needed | Bilingual content detected | `02-review/issue-log.md` |
| `translation-qa` | Bilingual content present; translation accuracy and scope mismatch check needed | Bilingual content detected | `02-review/issue-log.md` |

### Agents NOT Needed

| Agent | Reason |
|-------|--------|
| `redline-drafter` | Deliverable is comment-only (diligence-only); no redlines needed |
| `legal-book` | Not requested; only route if "illegal" flags require citation-based verification |
| `operational-sla` | May be needed if SLA clauses present; route only if detected during review |

---

## Artifacts (Must Be Populated)

### Intake Artifacts
- ✅ `00-intake/intake-checklist.md` (already populated)
- ✅ `00-intake/deal-brief.md` (already populated)

### Review Artifacts
- ⏳ `02-review/issue-log.md` (must be populated with clause-level findings: doc+clause ref, severity, why, suggested fix)
- ⏳ `02-review/risk-register.md` (must be populated with systemic/bundle risks: impact, likelihood, mitigation, owner/decision)
- ⏳ `02-review/clause-review-progress.md` (must be updated with review status per clause)
- ⏳ `02-review/open-questions.md` (must be populated if any blocking questions remain)
- ⏳ `02-review/review-checklist.md` (must be completed per `ssot/templates/review-checklist.md`)

### Output Artifacts
- ⏳ `04-output/exec-summary.md` (must be populated with: top risks, top asks, open questions, next steps, QA gate status)
- ⏳ `04-output/negotiation-asks.md` (must be populated with: prioritized asks, clause refs, fallbacks)

### Supporting Files
- ✅ `01-contracts/working/extract/*.md` (already converted)
- ✅ `01-contracts/received/*.docx` (originals in place)

---

## Traceability Scheme

- **Doc prefixes**: `A_` (TSA), `B_` (HMA), `C_` (PSA)
- **Issue ID format**: `A-001`, `B-001`, `C-001` (or use "Doc" column in issue-log)
- **Clause references**: Include doc prefix + clause number (e.g., "A-8", "B-19", "C-[section]")
- **Bundle traceability**: Bundle-level risks in `risk-register.md` link to relevant issue IDs

---

## Next Allowed Modes

- `_factory/mode/review.md` (recommended) — Execute stepwise clause review via progress tracking
- `_factory/mode/crosscheck.md` — After coverage is complete
- `_factory/mode/advise.md` — If drafting is requested
- `_factory/mode/summary.md` — Final outputs

---

## Notes

- **Two-pass approach**: Due to high urgency, Pass 1 focuses on Critical/Major sections only; Pass 2 expands coverage if time permits.
- **Bundle requirement**: All 3 documents must be reviewed together with cross-checks for alignment.
- **Traceability requirement**: Every top ask in negotiation-asks must link back to at least one issue-log entry.
- **QA gate**: Must achieve Green or Amber status before final deliverable; Red gate blocks sign-off.
- **Language policy**: All artifacts remain in English; clause text follows signing language requirement (EN-only).

