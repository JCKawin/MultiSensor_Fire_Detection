# BASELINES REPORT (agent fills; every number cites a results path or bib key)

Generated: <date>  Hardware: <ref env_report.md>  Commit: <hash>

## 1. Scope and method (5 lines)

## 2. Datasets obtained
(Table copied from datasets/CATALOG.md: only rows with status DOWNLOADED_*; one line on each dataset's best use.)
- Leakage findings: <from datasets/leakage_report.md>
- Multimodal search result: <summary of datasets/multimodal_search.md>

## 3. Literature summary and gap analysis
(Paste conclusions from literature/gap_analysis.md: nearest prior art and risk to novelty, verbatim.)

## 4. Systems reproduced
(Table from systems/CATALOG.md with Status. List BLOCKED/PARTIAL items with the exact reason.)

## 5. Results
### 5.1 Vision accuracy–latency  (results/X5.1)
### 5.2 Sensor models  (results/X5.2)
### 5.3 Cascade duty-cycle curve  (results/X5.3)
### 5.4 Fusion — PROXY, NOT EVIDENCE  (results/X5.4)
### 5.5 Quantization/export  (results/X5.5)

## 6. Reproduced vs published numbers (honest gap table)

## 7. Threats to validity
- Public data differ from the human's sensors (list which)
- Proxy pairing limits
- Laptop ≠ Pi 5 latency
- Dataset leakage residual risk
- Anything else observed

## 8. What I still need the human to provide
- Own synchronized recordings (schema: harness/SCHEMA.md §5)
- Pi 5 measurements via harness/pi_bench
- MLX90614 part number/FOV, flame sensor analog availability
- Severity scale decision
- All items in MANUAL_STEPS.md

## 9. Recommended baselines for the paper (≤10, ranked, one-line reason each)

## 10. Reproducibility
Commands to rebuild each environment and rerun each experiment (`run_all.sh`).
