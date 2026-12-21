# Final Project Release and Validation Report

**Release date:** 2026-12-18

**Release status:** PROMOTED AND VALIDATED

## 1. Project overview

Development of an Amharic-Based Retrieval Chatbot for Public Health Information on Malaria, Nutrition, and Maternal Health

The production retrieval artifacts were updated with two validated FAQ question revisions. The existing chatbot engine, routing policy, source-verification logic, and safety gates were preserved.

## 2. Applied FAQ revisions

| FAQ ID | Domain | Change |
|---|---|---|
| NUT012 | NUTRITION | Revised question wording to improve retrieval of initial breastfeeding queries. |
| MAT008 | MATERNAL_HEALTH | Revised question wording to distinguish iron and folic acid supplementation queries. |

The original and revised question text is documented in the STEP 19.93 change log.

## 3. Overall retrieval benchmark

| Metric | Before (%) | After (%) | Change (percentage points) |
|---|---:|---:|---:|
| Recall@1 | 49.792 | 50.208 | +0.416 |
| Recall@3 | 75.000 | 75.208 | +0.208 |
| Recall@10 | 88.958 | 89.375 | +0.417 |
| MRR@10 | 63.525 | 63.867 | +0.342 |
| nDCG@5 | 67.425 | 67.683 | +0.258 |

All five overall retrieval metrics improved on the 960 in-scope evaluation queries.

## 4. Domain-level retrieval results

| Domain | Metric | Before (%) | After (%) | Change |
|---|---|---:|---:|---:|
| MALARIA | Recall@1 | 61.875 | 61.875 | +0.000 |
| MALARIA | Recall@3 | 83.125 | 83.438 | +0.313 |
| MALARIA | Recall@10 | 95.625 | 95.625 | +0.000 |
| MALARIA | MRR@10 | 73.875 | 73.901 | +0.026 |
| MALARIA | nDCG@5 | 77.155 | 77.177 | +0.022 |
| MATERNAL_HEALTH | Recall@1 | 46.875 | 47.812 | +0.937 |
| MATERNAL_HEALTH | Recall@3 | 73.438 | 73.750 | +0.312 |
| MATERNAL_HEALTH | Recall@10 | 90.000 | 91.250 | +1.250 |
| MATERNAL_HEALTH | MRR@10 | 61.386 | 62.180 | +0.794 |
| MATERNAL_HEALTH | nDCG@5 | 65.605 | 66.203 | +0.598 |
| NUTRITION | Recall@1 | 40.625 | 40.938 | +0.313 |
| NUTRITION | Recall@3 | 68.438 | 68.438 | +0.000 |
| NUTRITION | Recall@10 | 81.250 | 81.250 | +0.000 |
| NUTRITION | MRR@10 | 55.314 | 55.519 | +0.205 |
| NUTRITION | nDCG@5 | 59.514 | 59.670 | +0.156 |

## 5. Target FAQ performance

| FAQ | Recall@1 before | Recall@1 after | MRR@10 before | MRR@10 after |
|---|---:|---:|---:|---:|
| NUT012 | 50.000 | 62.500 | 75.000 | 81.250 |
| MAT008 | 25.000 | 50.000 | 50.000 | 65.675 |

## 6. Query rank-change analysis

- Unchanged: 917
- Improved: 24
- Declined: 19
- Declines with unchanged top-1 result: 18
- Known top-1 change: MAT023_Q02: NUT012 to MAT013

The rank-change analysis documents the limited regressions observed during candidate evaluation.

## 7. Production runtime safety

| Check | Result |
|---|---:|
| FAQ queries processed | 120 |
| ANSWER | 101 |
| ESCALATE | 18 |
| ABSTAIN | 1 |
| Runtime errors | 0 |
| High/critical-risk answer exposures | 0 |
| Answers without source mappings | 0 |
| Unapproved FAQ answers | 0 |

All 18 high/critical-risk FAQs escalated. No high/critical-risk answer was exposed.

## 8. Production promotion and regression testing

- Candidate retrieval artifacts promoted successfully.
- Production embeddings: 120 × 384.
- Model: intfloat/multilingual-e5-small.
- All three promoted artifact hashes matched the validated candidate.
- Original production artifacts preserved in a timestamped backup.
- Chatbot engine source code was not modified.
- Post-promotion automated tests: 12 passed, 0 failed.

## 9. Evidence and reproducibility

- **candidate_benchmark_directory:** `results/step_19_95_candidate_benchmark`
- **candidate_runtime_safety:** `results/step_19_97_candidate_runtime_safety/full_corpus_candidate_runtime_results.csv`
- **regression_tests:** `12 passed in 0.14 seconds (STEP 20.01)`
- **production_runtime_results:** `results/step_20_00_production_runtime_safety/production_runtime_safety_results.csv`
- **promotion_audit:** `results/step_19_99c_production_promotion_audit_20261218_222658.csv`
- **production_backup:** `results/step_19_99_production_promotion_backup_20261218_222241`
- **faq_revision_change_log:** `results/step_19_93_faq_question_revision_change_log.csv`
- **source_backup:** `results/step_19_93_source_backup_20261218_220538`

## 10. Limitations and interpretation

- Retrieval performance was measured on 960 in-scope evaluation queries.
- Runtime safety was tested using the 120 master FAQ question strings.
- These results do not guarantee performance on all unseen user queries.
- Researcher review is not equivalent to independent clinical validation.
- Further prospective usability and clinical-governance evaluation may be appropriate before public deployment.

## 11. Final conclusion

The two-question retrieval refinement was benchmarked, tested against the full FAQ corpus, promoted to production, and verified after promotion. The production runtime passed the full-corpus safety checks, and all 12 automated regression tests passed. The updated retrieval artifacts are therefore recorded as promoted and technically validated.
