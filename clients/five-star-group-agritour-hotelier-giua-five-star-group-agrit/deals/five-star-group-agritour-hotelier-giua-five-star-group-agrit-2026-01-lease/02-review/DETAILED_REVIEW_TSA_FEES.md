# Issue Log - TSA §8 (Fees and Payment Terms)

**Review Date:** 2026-01-02  
**Agents:** `commercial-pricing` + `tax-vn` + `legal-risk-reviewer`  
**Doc:** A_TSA (Technical Services Agreement)  
**Clause:** §8 (Fees and payment terms)

---

## Critical Findings Summary

**Total Issues:** 8  
**Critical:** 3 🔴  
**Major:** 4 🟠  
**Minor:** 1 🟢

---

## Issue Log Entries

| ID | Doc | Clause / Section | Issue | Severity | Why it matters | Suggested fix / ask | Owner | Status |
|---:|---|---|---|---|---|---|---|---|
| **A-001** | A | §8.1 (Fees) | **Unlimited "additional visits" cost** - Advisor can conduct visits "as many as it deems necessary" at USD 2,000/visit + travel expenses with no cap | 🔴 **Critical** | Hotelier has **unlimited cost exposure**. If Advisor makes 50 visits over project duration, cost = USD 100K+ on top of base USD 140K fee. No approval/cap mechanism. | **Ask:** Cap additional visits at reasonable number (e.g., max 10 visits beyond included 6) OR require Hotelier pre-approval for visits beyond X number. **Fallback:** Monthly visit cap (e.g., max 2 visits/month). **Basis:** Commercial (cost predictability) | Commercial | Open |
| **A-002** | A | §8.3 (Additional Charge) | **Indefinite delay penalty** - USD 50,000/year penalty if hotel not open by June 30, 2030; runs **indefinitely** until opening with no cap | 🔴 **Critical** | If hotel opening delayed 5 years (e.g., due to force majeure, market conditions, permits), penalty = **USD 250K+**. No maximum penalty amount. No force majeure exception. June 30, 2030 is **5+ years away**; unrealistic timeline for complex hotel project. | **Ask:** Remove delay penalty entirely (services are advisory only; Advisor not responsible for delays). **Fallback 1:** Cap total penalty at USD 100K. **Fallback 2:** Add force majeure exception. **Fallback 3:** Extend deadline to June 30, 2035. **Basis:** Commercial (disproportionate penalty; Advisor doesn't control opening timeline) | Commercial | Open |
| **A-003** | A | §8.4 (Payment schedule) | **Front-loaded payments** - 90% (USD 126K) paid before services complete: 30% within 7 days, 30% at 6 months, 30% at 12 months, only 10% after Mockup approval | 🔴 **Critical** | If TSA terminates early (e.g., HMA not signed by Sept 30, 2025 per §7.2), Hotelier may have paid USD 126K+ but received incomplete services. **§7.2 says "no refund"**: "no further fees shall become payable" but doesn't require refund of fees already paid. | **Ask:** Reverse payment schedule to milestone-based: 25% at Phase I complete, 25% at Phase II complete, 25% at Phase III complete, 25% at Phase IV complete. **Fallback:** 30%-30%-20%-20% with last 20% only after final Phase IV deliverables approved. **Basis:** Commercial (align payment to value delivered; reduce pre-payment risk) | Commercial | Open |
| **A-004** | A | §8.7 (Proportional increase) | **Unilateral fee increase right** - Advisor has unilateral right to "proportionally increase" fees if scope changes (e.g., more facilities added), with vague approval mechanism | 🟠 **Major** | Advisor can raise fees mid-project without clear cap or approval process. "This fee must be agreed upon by both parties in good faith and reasonable" (last sentence §8.7) is weak - what if parties disagree? Mechanism for dispute unclear. | **Ask:** Remove unilateral increase right OR cap increases at 20% of base fee OR require written Hotelier consent before any fee increase effective. **Fallback:** Add dispute resolution mechanism (e.g., if parties can't agree within 30 days, refer to independent quantity surveyor). **Basis:** Commercial (prevent surprise cost increases) | Commercial | Open |
| **A-005** | A | §8.1 + §8.2 (Travel expenses) | **Undefined travel expense cap** - "All travel expenses" for additional visits reimbursed with no cap or standard (economy/business class? 5-star hotels?) | 🟠 **Major** | Open-ended reimbursement obligation. If Advisor books business class flights + luxury hotels for multiple staff, expenses could exceed visit fee itself. "Supporting documents and receipts" (§8.2) required but no reasonableness standard. | **Ask:** Cap travel expenses at USD 3,000 per visit OR specify economy class flights + 3-star hotel max OR require Hotelier pre-approval for expenses >USD 2,000 per visit. **Fallback:** "Reasonable and customary" travel expenses standard with examples. **Basis:** Commercial (cost predictability) | Commercial | Open |
| **A-006** | A | §8.6 (Late payment interest) | **10% annual late payment interest** - High rate; no grace period | 🟠 **Major** | 10% p.a. is above VN market rate for commercial contracts (typically 5-8%). No grace period (e.g., 7 days) before interest accrues. If Hotelier's bank delays wire transfer by 2 days, interest applies immediately. | **Ask:** Reduce to 5% p.a. with 10-day grace period. **Fallback:** Keep 10% but add 5-day grace period. **Basis:** Commercial (market standard); Legal - Vietnam Civil Code Art. 468 (late payment interest should be "reasonable") | Commercial | Open |
| **A-007** | A | §8.5 (Payment method) | **Cross-border payment to Spain** - Wire transfer to Spain (USD → EUR conversion risk; WHT may apply) | 🟠 **Major** | **FX risk:** Payment in USD to Spanish bank; Hotelier bears conversion cost/rate fluctuation. **WHT risk:** Vietnam may require withholding tax on service payments to foreign entity (Melia Spain). §8.1 says Hotelier pays "applicable taxes" but doesn't specify if Hotelier pays WHT or Advisor grosses up. **Tax residency unclear:** Is Melia Spain providing services "in Vietnam" (subject to VN tax)? | **Ask:** Clarify tax treatment: (1) Confirm if VN WHT applies (typically 10% on service fees to foreign contractors); (2) If WHT applies, who bears it? Require "gross-up" clause (Advisor receives full USD 140K net; Hotelier pays WHT on top) OR adjust fee to net of WHT (Hotelier pays USD 140K gross; Advisor receives USD 126K net after 10% WHT). (3) Add FX protection: payments in VND equivalent at prevailing rate. **Basis:** Legal - Vietnam Law on Tax Administration; needs verification by VN tax counsel | Tax-VN | Open |
| **A-008** | A | §8 (General) | **No change order process** - No mechanism to handle scope changes, disputes over deliverables, or approval delays | 🟢 **Minor** | If Hotelier requests additional services beyond 4 Phases (e.g., extra design iterations, site visits for tenant improvements), how are they priced? No change order form or approval process. §8.7 allows fee increases but process unclear. Could lead to disputes. | **Suggest:** Add change order clause: "Any services beyond those specified in §4 (Technical advisory services) shall be subject to a written change order signed by both parties, specifying scope, fee, and timeline. No additional fees shall be payable without such change order." **Basis:** Commercial (prevent scope creep disputes) | Legal | Open |

---

## Commercial Pricing Analysis

### Fee Structure Summary (from TSA §8):

| Fee Type | Amount (USD) | Trigger | Notes |
|----------|--------------|---------|-------|
| **Base Fee** | 140,000 | 4-phase advisory services | Includes up to 6 site visits |
| **Additional Visits** | 2,000 per visit (≤2 days) | Advisor discretion | **+ USD 1,000 per additional day** |
| **Travel Expenses** | Actual costs | Per additional visit | **No cap** |
| **Delay Penalty** | 50,000 per year | If not open by June 30, 2030 | **Runs indefinitely** |
| **Fee Increase** | "Proportional" | If scope changes | **No cap; vague approval** |

### Payment Schedule (from TSA §8.4):

| Milestone | % | Amount (USD) | Timing | Cumulative |
|-----------|---|--------------|--------|------------|
| Contract signing | 30% | 42,000 | Within 7 days | 30% |
| 6 months | 30% | 42,000 | 6 months from signing | 60% |
| 12 months | 30% | 42,000 | 12 months from signing | 90% |
| Mockup approval | 10% | 14,000 | After MHI approves Mockup Rooms | 100% |

**Risk:** If TSA terminates at month 13 (e.g., HMA not signed by Sept 30, 2025), Hotelier has paid **USD 126,000** (90%) but may have only received Phase I + partial Phase II services.

### Total Cost Exposure (Worst-Case Scenario):

```
Base Fee:                      USD 140,000
Additional Visits (e.g., 20):  USD  40,000  (20 visits × USD 2,000)
Travel Expenses (estimated):   USD  30,000  (20 visits × USD 1,500 avg)
Delay Penalty (5 years late):  USD 250,000  (5 years × USD 50,000)
                               ___________
TOTAL WORST-CASE:              USD 460,000
```

**vs. Base Contract Value:** USD 140,000

**Exposure Multiple:** **3.3x** of base fee

---

## Tax Risk Analysis

### Cross-Border Payment Issues:

1. **Vietnam Withholding Tax (WHT):**
   - **Likely applies:** TSA is service agreement; Melia Spain (foreign contractor) provides services "relating to Vietnam" (hotel project in Vietnam)
   - **Expected WHT rate:** 10% on service fees (Vietnam standard rate for foreign contractor services)
   - **Who pays:** §8.1 says Hotelier pays "applicable taxes" but doesn't specify if this is **gross-up** (Hotelier pays WHT on top of USD 140K) or **net** (USD 140K includes WHT; Advisor receives USD 126K net)
   - **Tax residency:** Melia Spain may trigger Vietnam tax obligations if services performed "in Vietnam" (site visits, approval processes)

2. **VAT (Value-Added Tax):**
   - **Likely exempt:** Foreign service provider to Vietnamese company for services consumed in Vietnam may be VAT-exempt OR subject to reverse-charge (Hotelier self-assesses VAT)
   - **Not addressed in TSA:** §8.1 mentions "applicable taxes" but no specific VAT treatment

3. **Foreign Contractor Tax (FCT):**
   - **May apply:** If Melia Spain has "permanent establishment" in Vietnam (arguable if extensive site visits/presence), Vietnam may assess FCT (combination of CIT + VAT on turnover)
   - **Rate:** Typically 5-10% of contract value depending on service type
   - **Risk:** If Vietnam tax authorities assess FCT retroactively, Hotelier may be liable for unpaid taxes

### Tax Compliance Gaps:

| Issue | Clause | Risk | Severity |
|-------|--------|------|----------|
| **No WHT gross-up clause** | §8.1, §8.5 | If Hotelier must withhold 10% WHT, Advisor only receives USD 126K net (not USD 140K as intended); creates fee dispute | 🟠 Major |
| **No VAT allocation** | §8.1 | Unclear if Hotelier or Advisor bears VAT (if applicable); potential for double-taxation or non-compliance | 🟠 Major |
| **No tax indemnity** | §8 (missing) | If Vietnam tax authorities assess additional taxes (FCT, late penalties), who pays? | 🟡 Moderate |
| **No tax residency reps** | §8 (missing) | Melia Spain should rep that it will comply with VN tax laws; no such rep exists | 🟡 Moderate |

---

## Legal Risk Analysis

### Liability & Disclaimer Issues:

**TSA §10 (No warranties)** states:
> "In performing services hereunder, the Advisor makes **no representation or warranty, express or implied**, regarding the sufficiency of any designs, plan or drawings provided under this Agreement. [...] Any responsibility of the Advisor hereunder shall be limited to deficiencies which are **directly attributable to the Advisor's failure to exercise the standard of care usually exercised by companies providing similar services**."

**Combined with §8 (Fees):**
- Hotelier pays USD 140K+ for advisory services
- Advisor disclaims all warranties (§10)
- If Advisor's designs are insufficient or project fails, Advisor's only obligation is to "correct" designs at no cost
- **No liability cap stated in §8 or §10**
- **No refund if TSA terminates early** (§7.2)

**Risk:** Hotelier pays significant fees upfront for advisory services that carry minimal Advisor accountability.

### Cross-Termination Risk (§7.2 + §8 interaction):

**TSA §7.2 (Cross termination):**
> "The Advisor will have the right... to early terminate this Agreement, with 10 calendar days prior written notice, with **no liability arising from such termination**, if: (i) the HMA... is not executed... by... September 30th, 2025..."

**Combined with §8.4 (Payment schedule):**
- If HMA not signed by Sept 30, 2025, Advisor can terminate TSA
- By Sept 30, 2025, Hotelier will have paid **USD 126K** (90% of base fee via 30%+30%+30% payments)
- §7.2 says "no further fees shall become payable" but **does NOT require refund**
- Hotelier loses USD 126K if project doesn't proceed to HMA

**Risk:** Hotelier bears 100% of financial risk; Advisor has no penalty for non-performance.

---

## Negotiation Asks (Prioritized)

### P1 (Critical - Must Fix):

1. **A-001: Cap additional visits**
   - **Ask:** Max 10 additional visits beyond included 6 (total max 16 visits)
   - **Fallback:** Require Hotelier pre-approval for visits beyond 10; monthly cap of 2 visits
   - **Rationale:** Prevent unlimited cost exposure (current risk: USD 40K+ in unplanned fees)

2. **A-002: Remove or cap delay penalty**
   - **Ask:** Delete §8.3 entirely (Advisor not responsible for opening delays)
   - **Fallback 1:** Cap total penalty at USD 100K (2 years)
   - **Fallback 2:** Add force majeure exception + extend deadline to 2035
   - **Rationale:** USD 250K+ penalty for delay outside Hotelier's control is disproportionate; Advisor provides advisory services only (not construction/operations)

3. **A-003: Milestone-based payment schedule**
   - **Ask:** Reverse to 25%-25%-25%-25% tied to Phase I/II/III/IV completion + Hotelier approval
   - **Fallback:** 30%-30%-20%-20% with final 20% after Phase IV deliverables approved
   - **Rationale:** Align payment to value delivered; reduce pre-payment risk if TSA terminates early (protect USD 126K exposure)

### P2 (Major - Strongly Recommend):

4. **A-004: Remove unilateral fee increase OR add approval mechanism**
   - **Ask:** Delete §8.7 OR require written Hotelier consent before any fee increase effective
   - **Fallback:** Cap fee increases at 20% of base fee + add dispute resolution (independent QS if parties can't agree)
   - **Rationale:** Prevent surprise mid-project cost increases

5. **A-005: Cap travel expenses**
   - **Ask:** Max USD 3,000 per visit OR economy flights + 3-star hotel standard
   - **Fallback:** "Reasonable and customary" standard + pre-approval for expenses >USD 2,000/visit
   - **Rationale:** Prevent luxury travel costs (could exceed visit fees)

6. **A-007: Clarify tax treatment + add gross-up**
   - **Ask:** Add clause: "All fees are exclusive of taxes. If Hotelier required to withhold taxes under Vietnam law, Hotelier shall pay additional amount such that Advisor receives full fee amount net of withholding. Hotelier shall provide Advisor with official tax receipts."
   - **Fallback:** Adjust fees to net-of-WHT basis (reduce fee by 10% to USD 126K if Advisor bears WHT)
   - **Rationale:** Clarify who bears Vietnam WHT (typically 10%); prevent fee disputes

### P3 (Moderate - Nice to Have):

7. **A-006: Reduce late payment interest + add grace period**
   - **Ask:** Reduce to 5% p.a. with 10-day grace period
   - **Fallback:** Keep 10% but add 5-day grace period
   - **Rationale:** 10% is above market; grace period prevents penalties for minor payment delays

8. **A-008: Add change order process**
   - **Suggest:** Add clause defining change order process for scope changes beyond 4 Phases
   - **Rationale:** Prevent scope creep disputes; clarify pricing mechanism for additional services

---

## Open Questions (for Client / Tax Counsel):

1. **Vietnam WHT rate confirmation:**
   - Is 10% WHT correct for foreign contractor service fees?
   - Does Melia Spain qualify for any tax treaty benefits (Spain-Vietnam DTA)?
   - Should Hotelier obtain tax ruling from Vietnam tax authorities before signing?

2. **Payment currency:**
   - Can payments be made in VND to avoid FX risk?
   - If USD required, should contract specify which party bears FX conversion costs?

3. **Cross-termination financial impact:**
   - If TSA terminates due to HMA not signing, what is client's acceptable loss amount?
   - Should client negotiate "partial refund" (e.g., refund 50% of unused fees if TSA terminates before Phase III)?

4. **Budget cap:**
   - What is client's maximum acceptable total cost for TSA (including additional visits, travel, penalties)?
   - Recommend setting hard cap in amendment (e.g., "Total fees under TSA shall not exceed USD 200K regardless of §8.1/§8.3/§8.7")

---

**Review completed:** 2026-01-02  
**Next:** HMA §19 (Management Fees) review

