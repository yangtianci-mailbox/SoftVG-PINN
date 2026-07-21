# Thirty-seed supplementary results

These files summarize the manuscript's synthetic baseline stability experiment
(`A1 = B2 = C2 = D2 = E1`). The ensemble contains 30 independent runs using
random seeds 1-30 and 4,000 PDE collocation points per run.

- `multiseed_30_raw_results.csv`: one row per seed (30 rows).
- `multiseed_30_all_parameters.csv`: learned VG-Mualem parameters for three layers and 30 seeds (90 rows).
- `multiseed_30_all_vg_errors.csv`: layer-wise curve and parameter errors for three layers and 30 seeds (90 rows).
- `multiseed_30_metrics_boxplot.png`: stability distributions across the 30 runs.
- `multiseed_30_vg_curves_overlay.png`: 30-seed VG-Mualem curve ensemble, ensemble mean, and reference curves.

The single-run scenario configurations use 8,000 PDE collocation points. Do not
treat differences between the 4,000-point ensemble and 8,000-point single-run
experiments as random-seed effects alone.
