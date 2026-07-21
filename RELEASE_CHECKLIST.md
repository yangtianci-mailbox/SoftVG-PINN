# Release checklist

Before publishing a tagged release:

- Confirm that `data/` contains only the documented synthetic benchmark and smoke-test inputs.
- Confirm that measured Ningxia soil-column files, field-specific configs, and field-derived outputs are absent.
- Confirm that scenario identifiers match A1-A6, B1-B4, C1-C3, D1-D4, and E1-E8, with no public single-layer case or legacy L/T identifiers.
- Confirm that the ablation script contains only the manuscript variants M1-M5.
- Confirm that `configs/multiseed_30.yaml` contains seeds 1-30 and 4,000 PDE collocation points per run, and that the corresponding supplementary CSV files contain 30 runs.
- Run the sensitive-content scan described in `DATA_AVAILABILITY.md`.
- Run `pytest`.
- Run `python experiments/run_single.py --config configs/smoke_test.yaml --device cpu`.
- Validate `CITATION.cff` with the GitHub citation-file validator.
- Add the archived release DOI to the manuscript and citation metadata when available.
