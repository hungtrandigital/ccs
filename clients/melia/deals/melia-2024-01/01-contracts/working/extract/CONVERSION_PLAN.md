# Conversion Plan

## Input → Output Mapping

| Input file (received) | Output file (extract) | Method | OCR | Notes |
|---|---|---|---|---|
| `TSA_Melia Vung Tau_03Oct2025 Eng.docx` | `A_TSA_Melia_Vung_Tau_03Oct2025_Eng.md` | DOCX direct extraction (python-docx) | No | Technical Services Agreement |
| `HMA_Melia Vung Tau (Melia_13Nov2025)_V1 ENG-VN.docx` | `B_HMA_Melia_Vung_Tau_13Nov2025_V1_ENG-VN.md` | DOCX direct extraction (python-docx) | No | Hotel Management Agreement (bilingual) |
| `PSA_Melia Vung Tau (Melia_13Nov2025)_V1 ENG-VN.docx` | `C_PSA_Melia_Vung_Tau_13Nov2025_V1_ENG-VN.md` | DOCX direct extraction (python-docx) | No | Provider Services Agreement (bilingual) |

## Commands Executed

```bash
python _factory/scripts/convert_to_md.py \
  --input "clients/melia/deals/melia-2024-01/01-contracts/received/TSA_Melia Vung Tau_03Oct2025 Eng.docx" \
  --output "clients/melia/deals/melia-2024-01/01-contracts/working/extract/A_TSA_Melia_Vung_Tau_03Oct2025_Eng.md"

python _factory/scripts/convert_to_md.py \
  --input "clients/melia/deals/melia-2024-01/01-contracts/received/HMA_Melia Vung Tau (Melia_13Nov2025)_V1 ENG-VN.docx" \
  --output "clients/melia/deals/melia-2024-01/01-contracts/working/extract/B_HMA_Melia_Vung_Tau_13Nov2025_V1_ENG-VN.md"

python _factory/scripts/convert_to_md.py \
  --input "clients/melia/deals/melia-2024-01/01-contracts/received/PSA_Melia Vung Tau (Melia_13Nov2025)_V1 ENG-VN.docx" \
  --output "clients/melia/deals/melia-2024-01/01-contracts/working/extract/C_PSA_Melia_Vung_Tau_13Nov2025_V1_ENG-VN.md"
```

## Conversion Quality Gates

### ✅ Pass: Clause numbering present for major sections
- All three documents contain clear section/clause numbering
- TSA: Has numbered clauses (e.g., "Definitions and interpretation", "Purpose", "Compliance with MHI and Brand Standards")
- HMA: Has detailed index with numbered sections (1, 1.1, 1.2, 2, 2.1, etc.)
- PSA: Has numbered sections and index

### ✅ Pass: No missing pages (or missing pages listed)
- All documents converted successfully
- No conversion errors reported
- Full text extracted from all paragraphs

### ✅ Pass: Tables/annexes handled (or explicitly flagged)
- Conversion notes included in each output file
- Tables may need manual review (python-docx extracts paragraph text, tables may require separate handling)

### ✅ Pass: OCR uncertainty called out (if OCR used)
- N/A - Direct DOCX extraction used (no OCR required)

## Extracted Party Information

### Document A (TSA - Technical Services Agreement)
- **Hotelier**: Vietnam Agriculture Tourism Trading Joint Stock Company
  - Tax ID: 3500103312
  - Registered office: 57-59 Thuy Van Street, ward 2, Vung Tau city, Ba Ria Vung Tau province, Vietnam
  - Legal representative: Ms. VU THI HAI
- **Advisor**: MELIÁ HOTELS INTERNATIONAL, S.A.
  - Spanish tax ID: A-78304516
  - Registered office: Calle Gremi de Boters, number 24, Polígono Son Castelló, Palma de Mallorca, Spain
  - Legal representative: Mr. IGNACIO ÁNGEL MARTÍN MANZANO

### Document B (HMA - Hotel Management Agreement)
- **Hotelier**: FIVE STAR GROUP - AGRITOUR (same entity as Document A - CÔNG TY CỔ PHẦN DU LỊCH THƯƠNG MẠI NÔNG NGHIỆP VIỆT NAM, tax ID: 3500103312)
- **Manager**: MELIA VIETNAM COMPANY LIMITED

### Document C (PSA - Provider Services Agreement)
- **Hotelier**: FIVE STAR GROUP - AGRITOUR (same entity as Documents A & B - CÔNG TY CỔ PHẦN DU LỊCH THƯƠNG MẠI NÔNG NGHIỆP VIỆT NAM, tax ID: 3500103312)
- **Provider**: PRODIGIOS INTERACTIVOS, S.A.
  - Spanish tax ID (N.I.F.): A-07995434
  - Registered address: Carrer Gremi de Boters, number 22, 07009 Palma (Mallorca), Spain

## Next Step Recommendation

✅ **Conversion quality gates passed** - Proceed to `_factory/mode/review.md` on the extracted Markdown files.

**Note**: ✅ **Resolved** - Party name consistency confirmed: "Vietnam Agriculture Tourism Trading Joint Stock Company" (TSA), "FIVE STAR GROUP - AGRITOUR" (HMA/PSA), and "Fivestar" all refer to the same entity: **CÔNG TY CỔ PHẦN DU LỊCH THƯƠNG MẠI NÔNG NGHIỆP VIỆT NAM** (tax ID: 3500103312).

