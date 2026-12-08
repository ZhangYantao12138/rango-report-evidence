# Rango proof-search experiments

Supporting records for **Using Failure Feedback in Rango Proof Search**, Russo Zhang, COMPSCI 587.

The course report cites these files as E1 through E9. Paths for the original local archives in E2 were shortened to filenames.

## Records cited in the report

- E1. [Run metrics and Coq checks](rango-review-2026-12-03/recomputed-results.csv)
- E2. [Paired and sensitivity audit](rango-review-2026-12-03/audit.json)
- E3. [Seed rerun and proof verification](rango-seed-repetitions/first-round/summary.json)
- E4. [Verified subtraction proof](rango-supplement/larger-model/verification/proof-verification/51539fa9275ba9f8-memory/generated-proof.v)
- E5. [Paired results and resource counts](rango-supplement/larger-model/summary.json)
- E6. [Independent verification audit](rango-supplement/larger-model/verification/analysis.json)
- E7. [Frozen theorem manifest](rango-supplement/new-theorems/cases.json)
- E8. [Paired results and resource counts](rango-supplement/new-theorems/summary.json)
- E9. [Independent verification audit](rango-supplement/new-theorems/verification/analysis.json)

## Recheck the 14B paired comparison
The [14B case manifest](rango-supplement/larger-model/cases.json) maps the independently verified runs to theorems and seeds. Run `python verify_14b.py` from this directory to regenerate the effect estimate, the theorem-level bootstrap interval, and the exact two-sided p-value.
