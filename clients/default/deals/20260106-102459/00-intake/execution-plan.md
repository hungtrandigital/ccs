# Execution Plan

## Overview

Deal: Melia Vung Tau Hotel Management (3-document bundle)
Goal: Negotiate
Risk: Medium
Deliverable: Tổng hợp theo bảng review

## Ordered Steps

### Step 1: Init Deal Workspace ✓ (Next)
**Mode**: `_factory/mode/init.md`
**Done means**: 
- Deal folder structure scaffolded
- All required artifact templates initialized
- Doc prefixes assigned (A=HMA, B=PSA, C=TSA)

### Step 2: Convert (if needed)
**Mode**: `_factory/mode/convert.md`
**Done means**: 
- All originals converted to Markdown (already done ✓)
- Completeness check passed
- Progress initialization completed via `integrity_check.py --update-progress`
- Extracted Markdown verified under `01-contracts/working/extract/`

### Step 3: Build Review Knowledge
**Mode**: `_factory/mode/knowledge.md`
**Done means**: 
- `02-review/review-knowledge.md` exists
- Relevant SSOT knowledge loaded (Vietnam law, tax, dispute resolution, data privacy)
- Bundle context documented (3-document relationships)

### Step 4: Review (Clause-by-clause)
**Mode**: `_factory/mode/review.md`
**Done means**: 
- One progress row per review run
- Issues logged in `02-review/issue-log.md` with severity
- All three documents (A, B, C) reviewed
- Vietnamese explanations provided for all proposals

### Step 5: Crosscheck (Bundle consistency)
**Mode**: `_factory/mode/crosscheck.md`
**Done means**: 
- Dispute resolution forum conflict identified and analyzed (SIAC vs VIAC)
- Cross-references verified across HMA/PSA/TSA
- Order of precedence checked
- Definitions consistency verified
- Term/termination alignment checked
- Liability/indemnity alignment checked

### Step 6: Advise (Drafting recommendations)
**Mode**: `_factory/mode/advise.md`
**Done means**: 
- Negotiation asks prepared from issue log
- Redline recommendations drafted
- Vietnamese explanations provided for all proposals
- Basis lines documented

### Step 7: Summary (Final outputs)
**Mode**: `_factory/mode/summary.md`
**Done means**: 
- Executive summary generated
- Review table completed (tổng hợp theo bảng review)
- QA gate status (Green/Amber/Red) assigned
- All deliverables ready for internal review and negotiation meeting

## Routing Rules

- **Bundle handling**: All 3 documents (HMA, PSA, TSA) treated as one deal
- **Issue IDs**: A-001, B-001, C-001 format
- **Language**: Proposals must include clear Vietnamese explanations
- **Crosscheck priority**: Dispute resolution forum conflict (SIAC/VIAC) requires special attention

## Gate Requirements

- **Before Review**: Convert completeness + progress initialization ✓ (already done)
- **Before Summary**: At least one issue-log entry + QA gate status
- **Before Final**: All three documents reviewed, crosschecked, and advised

## Special Notes

- Documents are bilingual (EN+VI) but proposals must explain clearly in Vietnamese
- Prevailing language: English (if conflict)
- Risk appetite: Medium
- All three documents must be signed together (bundle)

