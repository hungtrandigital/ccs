# Review Knowledge Pack (Per-deal)

Goal: collect the deal-specific review conditions, checklists, and legal/source references used during review, so clause reviews are consistent and traceable.

## 1) Deal conditions (from intake)

- Governing law signals: Vietnam (inferred from location: Vung Tau, Vietnam; parties are Vietnamese entities)
- Dispute forum signals: To be verified in contracts (check for VIAC arbitration, Vietnamese courts, or other forum)
- Languages and signing language requirement: Bilingual (English-Vietnamese) - all 3 documents are bilingual
- Risk appetite (Low/Medium/High): Medium (default - to be confirmed with client)
- Deliverable expectation: Memo/summary (per deliverable policy: `exec-summary.md` + `negotiation-asks.md` + tracked `issue-log.md`/`risk-register.md`)

## 2) Applicable policies / standards (repo)

- Severity scale: `ssot/standards/severity-scale.md`
- Review context (risk appetite lens): `ssot/policies/review-context.md`
- Governing law policy: `ssot/policies/governing-law-policy.md`
- Deliverable policy: `ssot/policies/deliverable-policy.md`

## 3) Domain checklists (use as prompts)

- General review checklist: `ssot/templates/review-checklist.md`
- Data/privacy checklist reference: `ssot/knowledge/data-privacy-notes.md`
- Tax checklist reference: `ssot/knowledge/tax-notes.md`
- VN legal source conventions: `ssot/knowledge/legal-sources-vn.md`

## 4) Clause "knowledge triggers" (best-effort mapping)

List the clause topics that require special checks/citations, and what sources to use.

| Topic | Trigger examples | What to check | Primary references |
|---|---|---|---|
| Dispute / arbitration | seat, forum, VIAC, court jurisdiction, governing law | enforceability in Vietnam, interim relief, cost rules, language of proceedings | `ssot/policies/governing-law-policy.md`, `ssot/knowledge/dispute-arbitration-vn.md` |
| Tax / gross-up | WHT, VAT, CIT, invoicing, management fees, service fees | allocation, compliance with Vietnam tax law, PE risk for foreign entities, VAT rate (8% temporary reduction), CIT Law 2025 | `ssot/knowledge/tax-notes.md`, `ssot/knowledge/legal-sources-vn.md` |
| Data/privacy | personal data, guest data, breach notice, cross-border transfer | controller/processor roles, breach notification timelines, cross-border transfer safeguards, Vietnam PDPD Law 2025 compliance | `ssot/knowledge/data-privacy-notes.md` |
| Liability/indemnity | cap, carve-outs, negligence, management liability, hotelier liability | mutuality, carve-outs alignment across HMA/PSA/TSA, caps scope and consistency | `ssot/standards/severity-scale.md` |
| Management fees / payment | base fee, incentive fee, payment terms, currency, invoicing | payment triggers, currency risk, tax allocation, audit rights | `ssot/knowledge/tax-notes.md` |
| Term / termination | initial term, renewal, termination for cause, termination for convenience | alignment across bundle, survival clauses, termination consequences | General review checklist |
| Bundle consistency | definitions, precedence, term alignment, liability alignment | Order of precedence across HMA/PSA/TSA, definition consistency, cross-document term/liability alignment | `ssot/templates/review-checklist.md` (Section 3) |

## 5) "Needs verification" tracker

When a legal basis is required but cannot be verified from provided sources, list it here (and link to `02-review/open-questions.md`).

- Vietnam Personal Data Protection Law 2025: Specific breach notification timelines and cross-border transfer adequacy decisions (see `ssot/knowledge/data-privacy-notes.md`)
- Corporate Income Tax Law No. 67/2025/QH15: Full text needed to verify PE thresholds and service-related CIT rules for hotel management agreements (see `ssot/knowledge/tax-notes.md`)
- VAT temporary reduction: Primary instrument citation needed (currently confirmed from secondary sources only - see `ssot/knowledge/legal-sources-vn.md`)

## 6) Deal-specific notes

- **Bundle structure**: 3 documents must be reviewed together:
  - HMA: Hotel Management Agreement (FIVE STAR GROUP - AGRITOUR ↔ MELIA VIETNAM COMPANY LIMITED)
  - PSA: Provider Services Agreement (FIVE STAR GROUP - AGRITOUR ↔ PRODIGIOS INTERACTIVOS, S.A.)
  - TSA: Technical Advisory Services Agreement (Vietnam Agriculture Tourism Trading Joint Stock Company ↔ MELIÁ HOTELS INTERNATIONAL, S.A.)
- **Document prefixes**: Use HMA, PSA, TSA as doc identifiers in issue-log (or A, B, C if preferred)
- **Key focus areas for hotel management agreements**:
  - Management fee structure and payment mechanics
  - Hotelier vs Manager responsibilities and risk allocation
  - Brand standards compliance and operational control
  - Data processing (guest data, employee data) and Vietnam PDPD Law 2025 compliance
  - Tax implications (VAT, WHT, CIT) for cross-border service fees
  - Construction/technical services alignment with HMA requirements

