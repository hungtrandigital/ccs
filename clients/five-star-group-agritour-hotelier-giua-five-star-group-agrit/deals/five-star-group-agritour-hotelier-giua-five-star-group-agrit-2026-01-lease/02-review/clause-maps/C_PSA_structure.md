# Document Structure Map: C_PSA (Provider Services Agreement)

**Document ID:** C  
**Full name:** Provider Services Agreement (Hợp đồng Cung cấp Dịch vụ)  
**Date:** [●] 2025  
**Language:** Bilingual (English / Vietnamese)  
**Contract type:** Service Agreement (Ancillary services for hotel operations)  
**Page count:** 1,580 lines  
**Status:** ⚠️ **DRAFT** (noted at line 11: "DRAFT SUBJECT TO CHANGES, DUE DILIGENCE PROCESS AND NEGOTIATION")

---

## Document Profile

**Parties:**
- **Hotelier:** Five Star Group - Agritour (Chủ khách sạn)
- **Provider:** Prodigios Interactivos, S.A. (Spanish company, Tax ID: A-07995434)

**Hotel:** Melia Vung Tau (in Vung Tau, Vietnam)

**Purpose:** Provider (member of MHI Group) provides hospitality-related ancillary services to the Hotel as complement to Manager's services under HMA (Doc B)

**Key characteristics:**
- Bilingual format (English + Vietnamese)
- ⚠️ **DRAFT status** - contract not final
- Links to HMA (Doc B) - described as "integral and inseparable part"
- Provider is affiliated with Manager (both members of MHI Group)

**Scope:** Provider Core Services, Provider Non-Core Services, Third Party Core Services, Brand IT System Package, Loyalty Programmes

---

## Section Structure (from first 200 lines)

Based on initial review:

| Doc | Clause | Topic | Immediate Risks | Recommended Agent |
|-----|--------|-------|----------------|-------------------|
| C | Preamble | Background & relationship to HMA | DRAFT status warning | legal-risk-reviewer |
| C | §1 | Definitions and interpretation | Terms defined in HMA apply | terminologist, proofreader |
| C | §2 | Hotelier's incorporation, authority and title | Representations & warranties (same as HMA §2) | legal-risk-reviewer |
| C | §3 | Relationship between the parties | Relation to HMA, commercial relationship | legal-risk-reviewer, clause-conflict-checker |
| C | ... | *(Full structure TBD - need complete document review)* | | |

---

## Critical Observations

### 🔴 DRAFT STATUS WARNING
**Line 11-13:**
> "DRAFT SUBJECT TO CHANGES, DUE DILIGENCE PROCESS AND NEGOTIATION"  
> "BẢN NHÁP CÓ THỂ THAY ĐỔI, PHỤ THUỘC VÀO QUÁ TRÌNH THẨM ĐỊNH VÀ ĐÀM PHÁN"

**Risk:** Contract is not final; terms may change; uncertain enforceability

**Recommendation:** Flag to client - should not sign DRAFT version; request final version

### Link to HMA (Doc B)

**Line 107-109:**
> "Capitalised terms used in this Agreement have the meanings given to them in this clause 1.1 (Definitions) or, in lack of definition in this clause thereof, those shall have the meaning given to them as per the HMA."

**Line 191-193 (§3.1):**
> "The HMA represents an integral and inseparable part of this Agreement. The parties hereto will not infringe upon and shall honour the HMA."

**Implications:**
- PSA dependent on HMA
- PSA terms incorporate HMA definitions
- If HMA terminates, PSA likely terminates too (need to check cross-termination clause)

### Provider vs. Manager Relationship

**Preamble (line 79-81):**
> "The MHI Group, of which the Manager and the Provider are members, is engaged in the management of hotel operations worldwide."

**Implication:** Provider and Manager are affiliates (both in MHI Group) - potential conflict of interest; bundled pricing strategy

---

## Gaps / Risks (Preliminary - based on first 200 lines only)

### 1. DRAFT Status
- **Risk:** Not final contract; terms subject to change
- **Action:** Client should NOT sign this version; request final executed copy
- **Agent:** `legal-risk-reviewer`

### 2. Incomplete Review
- **Status:** Only reviewed first 200 lines (of 1,580 total)
- **Missing:** Fee structure, scope of services, termination rights, liability, dispute resolution
- **Action:** Full clause-by-clause review required
- **Agent:** `doc-mapper` (to complete structure map)

### 3. Cross-dependency with HMA
- **Link:** PSA "integral and inseparable part" of HMA
- **Risk:** Cascade termination if HMA terminates
- **Action:** Check for cross-termination clause (similar to TSA Schedule 11 §3 and HMA §28)
- **Agent:** `clause-conflict-checker`

### 4. Bilingual Translation Risk
- **Status:** Bilingual EN/VI (1,580 lines)
- **Risk:** Translation mismatches in fees, scope, liability
- **Action:** Run `terminologist` + `translation-qa` before legal/commercial review
- **Agent:** `terminologist`, `translation-qa`

### 5. Third-party Provider Services
- **Scope:** Provider provides "ancillary services" complementary to Manager's services
- **Risk:** Unclear delineation between Manager services (HMA) vs. Provider services (PSA); potential duplicate fees
- **Action:** Compare HMA Schedule 4 (Services & Systems Table) with PSA scope
- **Agent:** `commercial-pricing`, `clause-conflict-checker`

---

## Bundle Cross-Check Notes

**Link to HMA (Doc B):**
- §3.1: PSA is "integral and inseparable part" of HMA
- §1: PSA uses HMA definitions
- **ACTION:** Check HMA §28 ("Provider services agreement cross termination") for reciprocal link

**Link to TSA (Doc A):**
- No direct reference observed in first 200 lines
- **ACTION:** Check PSA for any reference to TSA or cross-termination clause

**Provider = Affiliate of Manager:**
- Both Provider (Prodigios Interactivos, S.A.) and Manager (Melia Vietnam Company Limited) are members of MHI Group
- **Risk:** Bundled services from related parties; pricing may not be arm's length
- **Agent:** `commercial-pricing`, `legal-risk-reviewer`

---

## Next Steps for PSA Structure Map Completion

### 1. Read full PSA document (lines 200-1,580)
**Priority sections to find:**
- Fee structure & payment terms (likely mid-document)
- Scope of services (Provider Core Services, Provider Non-Core Services, Third Party Core Services)
- Brand IT System Package costs
- Loyalty Programme fees (MeliáRewards, etc.)
- Termination rights & cross-termination clauses
- Liability & indemnity
- Governing law & dispute resolution
- Data protection (guest data in loyalty programs)

### 2. Compare PSA scope vs. HMA scope
**Check for overlap:**
- Pre-opening services (HMA §6 vs. PSA scope)
- IT services (HMA §12 vs. PSA "Brand IT System Package")
- Marketing/Sales (HMA §10-11 vs. PSA services)
- Loyalty programs (HMA §11.4 vs. PSA)

### 3. Identify cross-termination clauses
**Expected clause:** PSA should have cross-termination with HMA (reciprocal to HMA §28)

---

## Routing & Next Steps

### Immediate actions:
1. **Flag DRAFT status to client** - DO NOT SIGN this version
2. **Complete PSA structure map** - read full document (lines 200-1,580)
3. **Run bilingual pre-check** (`terminologist` + `translation-qa`) on PSA key clauses

### Core agents (after structure map complete):
- **`legal-risk-reviewer`:** DRAFT status risk, relationship to HMA, liability, termination
- **`commercial-pricing`:** Fee structure, scope of services, duplicate costs vs. HMA
- **`tax-vn`:** Cross-border payments to Spanish Provider, VAT, withholding tax
- **`clause-conflict-checker`:** PSA vs. HMA scope overlap, cross-termination consistency
- **`terminologist` + `translation-qa`:** Bilingual EN/VI alignment
- **`data-privacy`:** Loyalty program data handling, guest data
- **`vn-law-compliance`:** Governing law, compliance obligations
- **`dispute-arbitration`:** Dispute resolution clause

---

## Risk Summary (Preliminary - first 200 lines only)

| Risk Category | Severity | Summary |
|---------------|----------|---------|
| **Contract Status** | 🔴 Critical | **DRAFT** version - not final; terms subject to change; client should NOT sign |
| **Cross-dependency** | 🔴 Critical | PSA "integral and inseparable part" of HMA; cascade termination risk |
| **Commercial** | 🟠 Major | Provider = MHI affiliate (same group as Manager); bundled services; pricing not arm's length? |
| **Translation** | 🟠 Major | 1,580 lines bilingual - EN/VI mismatch risk |
| **Scope Overlap** | 🟡 Moderate | Potential duplicate fees (PSA services vs. HMA services) - requires detailed comparison |
| **Incomplete Review** | 🟡 Moderate | Only first 200 lines reviewed; fee structure, termination, dispute clauses TBD |

---

## Recommended Review Priority

1. **URGENT:** Alert client to **DRAFT status** - request final version before signing
2. **HIGH:** Complete PSA structure map (read full document)
3. **HIGH:** Bilingual pre-check (`terminologist` + `translation-qa`) on fees, scope, termination
4. **MEDIUM:** Compare PSA scope vs. HMA Schedule 4 (Services & Systems Table) for overlap
5. **MEDIUM:** Check cross-termination consistency (PSA ↔ HMA, PSA ↔ TSA)
6. **LOW:** Other clauses (after structure map complete)

---

**Map status:** ⚠️ **INCOMPLETE** (only first 200 lines reviewed)  
**Next:** Complete full document review to populate detailed clause map  
**Map started:** 2026-01-02  
**Completion ETA:** After reading lines 200-1,580

