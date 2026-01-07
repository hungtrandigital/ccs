# Bundle Overview: Melia Vung Tau Hotel Management Package

**Client:** Five Star Group - Agritour  
**Counterparty:** Melia Group (Melia Hotels International, S.A. + Melia Vietnam + Prodigios Interactivos, S.A.)  
**Hotel:** Melia Vung Tau (460 keys, Vung Tau City, Vietnam)  
**Date:** 2026-01-02

---

## Bundle Structure

This is a **3-document bundle** for hotel management services:

| Doc | Agreement | Parties | Purpose | Language | Status |
|-----|-----------|---------|---------|----------|--------|
| **A** | **TSA** - Technical Advisory Services Agreement | Hotelier ↔ **Melia Hotels International, S.A.** (Spain) | Pre-development technical advisory (4 phases: concept → schematic → detailed design → construction) | English only | Unknown |
| **B** | **HMA** - Hotel Management Agreement | Hotelier ↔ **Melia Vietnam Company Limited** | Hotel operations management (long-term) | Bilingual (EN/VI) | Unknown |
| **C** | **PSA** - Provider Services Agreement | Hotelier ↔ **Prodigios Interactivos, S.A.** (Spain) | Ancillary services (IT, loyalty programs, etc.) | Bilingual (EN/VI) | ⚠️ **DRAFT** |

---

## Critical Bundle Findings

### 🔴 **CRITICAL ISSUE #1: PSA is DRAFT**

**Doc C (PSA) Line 11:**
> "DRAFT SUBJECT TO CHANGES, DUE DILIGENCE PROCESS AND NEGOTIATION"

**Risk:** Contract is not final; terms subject to change; client should NOT sign this version

**Recommendation:** Request final executed version of PSA before signing any documents

---

### 🔴 **CRITICAL ISSUE #2: Cross-Termination Cascade**

All 3 agreements are interconnected via cross-termination clauses:

| From | To | Cross-Termination Clause | Trigger | Impact |
|------|-----|--------------------------|---------|--------|
| **TSA (A)** | **→ HMA (B)** | TSA §7.2 | HMA not signed by Sept 30, 2025 **OR** HMA later terminates | TSA auto-terminates |
| **HMA (B)** | **→ TSA (A)** | HMA Schedule 11 §3 | TSA terminates | HMA may terminate |
| **HMA (B)** | **→ PSA (C)** | HMA §28 | PSA terminates | HMA affected |
| **PSA (C)** | **→ HMA (B)** | PSA §3.1 | HMA terminates | PSA likely terminates (PSA is "integral and inseparable part" of HMA) |

**Risk:** If ANY ONE agreement terminates, ALL THREE may cascade-terminate

**Implication:**
- Termination of TSA → triggers HMA termination → triggers PSA termination
- High interdependency; limited flexibility to terminate individual agreements

---

### 🔴 **CRITICAL ISSUE #3: Multiple Melia Entities = Bundle Pricing**

Three different Melia entities provide services:

| Entity | Country | Role | Fees |
|--------|---------|------|------|
| **Melia Hotels International, S.A.** | Spain | Technical Advisor (TSA) | USD 140,000 + additional visits + delay penalties |
| **Melia Vietnam Company Limited** | Vietnam | Hotel Manager (HMA) | Management fees % of revenue (TBD from HMA §19) |
| **Prodigios Interactivos, S.A.** | Spain | Service Provider (PSA) | Ancillary service fees (TBD from PSA) |

**All three are members of MHI Group (related parties)**

**Risk:**
- **Bundled pricing** from affiliated entities
- **Not arm's length** - pricing may not be market competitive
- **Tax implications:** Transfer pricing risk (VN tax authorities may challenge)
- **Duplicate fees:** Overlap between TSA/HMA/PSA services (e.g., pre-opening, IT, marketing)

---

### 🟠 **MAJOR ISSUE #4: Scope Overlap (Potential Duplicate Fees)**

| Service Area | TSA (A) | HMA (B) | PSA (C) | Overlap Risk |
|--------------|---------|---------|---------|--------------|
| **Pre-opening** | Phase IV: Construction advisory | §6: Pre-Opening services | Unknown (DRAFT) | 🟠 HIGH |
| **IT Systems** | Not in scope | §12: IT services | "Brand IT System Package" | 🟠 HIGH |
| **Marketing** | Not in scope | §10: Marketing & communication | Unknown (DRAFT) | 🟡 MEDIUM |
| **Loyalty Programs** | Not in scope | §11.4: Loyalty Programmes | Loyalty program services | 🟠 HIGH |
| **Technical advisory** | 4 phases (concept → construction) | §4: Construction participation | Not in scope | 🟡 MEDIUM |

**Risk:** Hotelier may pay multiple times for the same or similar services

**Action:** Detailed scope comparison required (TSA vs. HMA §4-6 vs. PSA services)

---

### 🟠 **MAJOR ISSUE #5: Front-Loaded Payments (TSA)**

**TSA §8.4 Payment Schedule:**
- 30% within 7 days of signing
- 30% within 6 months
- 30% within 12 months
- 10% after Mockup Rooms approval

**Total: 90% paid before services complete**

**Risk:** If TSA terminates early (e.g., HMA not signed by Sept 30, 2025), Hotelier may have paid USD 126,000+ but received incomplete services

**TSA §7.2:** "Should this Agreement be so terminated, then the Hotelier shall immediately make any payments already due... no further fees shall become payable"

**Implication:** No refund if TSA terminates early; Hotelier loses money

---

### 🟠 **MAJOR ISSUE #6: Delay Penalties (TSA)**

**TSA §8.3 Additional Charge:**
> "If the Hotelier does not open the Hotel by June 30th, 2030, an additional charge of USD 50,000 will be imposed and automatically charged by the Advisor to the Hotelier in every 12 months from June 30th, 2030, until the Hotel officially opening."

**Risk:**
- **USD 50,000/year penalty** if hotel not open by June 30, 2030 (5+ years away)
- Penalty runs **indefinitely** until opening
- No cap on total penalty amount
- No force majeure exception mentioned

**Also: HMA §4.7 Delays** (need to check if similar penalties apply)

---

## Bundle Dependencies Diagram

```
   TSA (A)                    HMA (B)                    PSA (C)
   -------                    -------                    -------
   Melia Spain  ─────────────→ Melia Vietnam ←────────── Prodigios Spain
   (Advisor)    Cross-term     (Manager)      Cross-term (Provider)
                §7.2 / Sch11§3                §28 / §3.1
       │                            │                        │
       │         Pre-dev Advisory   │   Operations Mgmt      │   Ancillary Services
       │                            │                        │
       └────────────────────────────┴────────────────────────┘
                          HOTELIER
                 (Five Star Group - Agritour)
                    Pays fees to all 3
```

---

## Key Commercial Terms Summary

### TSA (A) Fees:
- **Base fee:** USD 140,000 (90% front-loaded)
- **Additional visits:** USD 2,000/visit (+ travel expenses)
- **Delay penalty:** USD 50,000/year if not open by June 30, 2030
- **Payment:** Wire transfer to Spain (forex + tax implications)

### HMA (B) Fees:
- **Management fees:** % of revenue (TBD - requires HMA §19 detailed review)
- **FF&E Reserve:** Annual funding requirement (TBD - HMA §14, §18)
- **Additional services:** Melia Core Services, Provider Core Services, Non-Core Services, Reservation Expenses, IT System Contribution (TBD - HMA §19.3)

### PSA (C) Fees:
- **Unknown** - DRAFT status; full fee structure TBD

---

## Governing Law & Dispute Resolution

| Doc | Governing Law | Dispute Resolution | Arbitration Seat | Language |
|-----|---------------|-------------------|------------------|----------|
| **TSA (A)** | Vietnam | VIAC Arbitration | Ho Chi Minh City | English |
| **HMA (B)** | TBD (HMA §31.14) | TBD (HMA §31.15) | TBD | TBD |
| **PSA (C)** | TBD (DRAFT) | TBD (DRAFT) | TBD | TBD |

**Good:** TSA uses VN law + VIAC (favorable for Hotelier)

**Action:** Check HMA and PSA for consistent governing law/dispute resolution

---

## Missing Documents / Incomplete Terms

### TSA (A):
1. **Annex A:** "List of Required Documents and Information" referenced but not provided
2. **Rating:** Undefined (referenced in preamble)
3. **MHI and Brand Standards:** Not attached (core compliance obligation)
4. **Handover Date:** Undefined

### HMA (B):
1. **Schedule 5:** Site Plan [pending]
2. **Schedule 12:** Restriction Zone Delineation [pending]
3. **Schedule 11 §2:** Suspensive Condition - details unknown

### PSA (C):
1. **ENTIRE DOCUMENT:** DRAFT status
2. **Fee structure:** Unknown
3. **Scope of services:** Incomplete (only first 200 lines reviewed)

---

## Language Policy Compliance

Per `_factory/workflow/language-policy.md`:

| Doc | Contract Language | Signing Language Requirement | Compliant? |
|-----|-------------------|------------------------------|-----------|
| **TSA (A)** | English only | EN-only | ✅ Yes (no VN version required if parties agree) |
| **HMA (B)** | Bilingual (EN + VI) | Bilingual | ✅ Yes (need to check prevailing language clause) |
| **PSA (C)** | Bilingual (EN + VI) | Bilingual | ⚠️ DRAFT - need final version |

**Action:** Check HMA and PSA for "prevailing language in case of conflict" clause

---

## VN Law Compliance Red Flags

### 1. MHI Standards Override Local Law (TSA §2)
> "In cases where MHI standards are more stringent than local regulations, MHI standards shall take precedence and be applied."

**Risk:** May violate VN mandatory law (labor, safety, construction codes)

### 2. Employer Obligations (HMA §13)
**Risk:** Manager vs. Hotelier as legal employer; VN Labor Code compliance

### 3. Tax Obligations
- **TSA:** Cross-border payments to Spain (VAT, withholding tax)
- **PSA:** Cross-border payments to Spain (VAT, withholding tax)
- **All:** Transfer pricing risk (related party transactions)

### 4. Data Protection (HMA §31.12, PSA loyalty programs)
**Risk:** PDPA compliance for guest data; EU GDPR if Melia Spain receives data

---

## Next Steps: Bilingual Pre-Check

Before deep legal/commercial review, run bilingual pre-check on:

### HMA (B) - Priority Terms (EN ↔ VI alignment):
1. **§19:** Fees, Management Fees, Additional services
2. **§27:** Early termination, grounds, liability
3. **§3.6:** Risks and liabilities
4. **§13:** Employer, personnel obligations
5. **§21:** Tax obligations
6. **§31.12:** Data protection, Personal Data
7. **§31.14-15:** Governing law, dispute resolution
8. **Schedule 11:** Performance Test, Suspensive Condition, Cross termination

### PSA (C) - Priority Terms (EN ↔ VI alignment):
1. **Fees structure** (TBD - need to find clause)
2. **Scope of services** (Provider Core Services, Non-Core Services)
3. **Termination** (cross-termination with HMA)
4. **Liability & indemnity**
5. **Governing law & dispute resolution**

---

## Risk Summary Matrix

| Risk Category | TSA (A) | HMA (B) | PSA (C) | Bundle Impact |
|---------------|---------|---------|---------|---------------|
| **Contract Status** | 🟢 Unknown | 🟢 Unknown | 🔴 **DRAFT** | 🔴 Cannot sign bundle with DRAFT PSA |
| **Cross-Termination** | 🔴 Critical | 🔴 Critical | 🔴 Critical | 🔴 Cascade termination across all 3 |
| **Commercial/Pricing** | 🔴 Critical | 🔴 Critical | 🟠 Unknown | 🔴 Related party pricing; front-loaded; duplicate fees |
| **Liability** | 🔴 Critical | 🔴 Critical | 🟠 Unknown | 🔴 One-sided disclaimers; unclear allocation |
| **Compliance (VN Law)** | 🟠 Major | 🟠 Major | 🟠 Unknown | 🟠 Labor, tax, data protection risks |
| **Translation (EN/VI)** | 🟢 N/A (EN-only) | 🟠 Major | 🟠 Unknown | 🟠 Bilingual mismatch risk (HMA + PSA) |
| **Operational/SLA** | 🟡 Moderate | 🟠 Major | 🟡 Unknown | 🟡 Deliverables, timelines, standards |
| **Incomplete Terms** | 🟡 Moderate | 🟡 Moderate | 🔴 Critical | 🔴 Missing annexes; DRAFT PSA; pending schedules |

---

## Recommended Bundle Review Approach

### Phase 1: Pre-Check (BEFORE deep review)
1. ✅ **DONE:** Generate structure maps (A, B, C)
2. **TODO:** Bilingual terminology check (HMA + PSA critical clauses)
3. **TODO:** Alert client to PSA DRAFT status + request final version

### Phase 2: Critical Clauses (Priority 1)
1. **Commercial:** TSA §8, HMA §19, PSA fees
2. **Termination:** TSA §7.2, HMA Schedule 11 §3 + §27, PSA cross-term
3. **Liability:** TSA §10, HMA §3.6, PSA liability clauses

### Phase 3: Bundle Cross-Check
1. **Scope overlap:** TSA vs. HMA §4-6 vs. PSA services
2. **Cross-termination consistency:** A ↔ B ↔ C
3. **Pricing consistency:** Related party fees; arm's length test

### Phase 4: Compliance Review
1. **VN Law:** Labor (HMA §13), tax (all), data (HMA §31.12, PSA)
2. **Governing law:** Consistency across A/B/C
3. **Dispute resolution:** VIAC vs. other forums

### Phase 5: Operational Review
1. **SLA:** Deliverables, timelines, acceptance criteria
2. **Hotel operations:** Standards, systems, maintenance
3. **Pre-opening:** TSA Phase IV vs. HMA §6 vs. PSA

---

**Bundle Overview completed:** 2026-01-02  
**Next:** Bilingual pre-check (HMA + PSA) → Critical clause review → Bundle cross-check

