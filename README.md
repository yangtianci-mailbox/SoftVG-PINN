# SoftVG-PINN

SoftVG-PINN estimates layer-specific effective van Genuchten-Mualem hydraulic functions from transient water-content observations. The implementation combines a shared differentiable state network, smooth layer masks, VG-Mualem consistency, a scaled Richards-equation residual, and weak prior regularization.

This repository is organized as a reproducibility package for the accompanying manuscript. It contains the Python package, experiment configurations, tests, synthetic HYDRUS-1D benchmark outputs, and synthetic multi-seed supplementary results.

## Data availability and privacy

Only synthetic HYDRUS-1D benchmark data are included in this public repository. The measured Ningxia soil-column datasets, their field-specific configuration files, and field-derived outputs are intentionally excluded.

See [DATA_AVAILABILITY.md](DATA_AVAILABILITY.md) for the complete inclusion and exclusion policy. Do not add restricted measured data under a different filename or location.

## Repository layout

```text
softvg_pinn/            Python package: model, losses, data loading, metrics, and plotting
configs/                Ready-to-run baseline, smoke-test, and synthetic scenario configs
configs/templates/      Noise and sparse-observation templates; generated inputs not included
experiments/            Command-line entry points for training and experiment batches
data/example/           Small synthetic smoke-test dataset
data/synthetic/         Public synthetic HYDRUS-1D benchmark outputs
data/raw/               Intentionally empty and ignored except for its README
docs/                   HYDRUS scenario definitions and parameter settings
supplementary/          Synthetic 30-seed summary tables and figures
tests/                  Unit tests
results/                Generated training outputs; ignored by Git
figures/                Collected figures; ignored by Git except for its README
```

## Coordinate convention

The model uses `x = 0 cm` at the soil surface and `x < 0` downward. A layer from 0 to 50 cm depth is represented as:

```yaml
top: 0
bottom: -50
```

HYDRUS exports commonly use positive-downward depth. Set `depth_positive_downward: true` in the YAML configuration to convert the input coordinate to the model convention.

## Installation

Python 3.10 or newer is required.

Using Conda:

```bash
conda env create -f environment.yml
conda activate softvg-pinn
```

Using `venv`:

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Quick smoke test

The smoke test uses the included small synthetic CSV and runs on CPU:

```bash
python experiments/run_single.py --config configs/smoke_test.yaml --device cpu
```

Expected output:

```text
results/debug_smoke_test/
  config_used.yaml
  metadata.json
  model.pt
  figures/
  tables/
```

## Run the included baseline

The baseline configuration already points to the public synthetic workbook:

```bash
python experiments/run_single.py --config configs/baseline.yaml
```

The manuscript reference configuration is `A1 = B2 = C2 = D2 = E1`. Ready-to-run scenario configs follow the manuscript groups exactly: A1-A6 for infiltration forcing, B1-B4 for initial condition, C1-C3 for observation duration, D1-D4 for multilayer structure, and E1-E8 for texture arrangement. The homogeneous single-layer case is excluded.

Run a specific synthetic scenario with its descriptive configuration filename, for example:

```bash
python experiments/run_single.py \
  --config configs/scenarios/a2_weak_infiltration.yaml
```

Run every ready-to-run synthetic scenario:

```bash
python experiments/run_scenarios.py
```

The files in `configs/templates/` describe noise and sparse-observation experiments whose generated inputs are not included. They are kept outside the default scenario glob so `run_scenarios.py` does not fail on missing template inputs.

## Multi-seed and ablation experiments

Run the 30-seed ensemble:

```bash
python experiments/run_multiseed.py --config configs/multiseed_30.yaml
```

The dedicated configuration contains seeds 1-30 and sets `n_collocation: 4000`,
so no seed list is required on the command line. `--seeds` remains available as
an explicit override for short diagnostic subsets.

Run the ablation suite:

```bash
python experiments/run_ablation.py --config configs/baseline.yaml
```

The script implements the five consecutively numbered manuscript variants:

| Variant | Definition |
| --- | --- |
| M1 | Data and VG-Mualem consistency losses |
| M2 | M1 plus the Richards-equation residual |
| M3 | Complete SoftVG-PINN with weak prior regularization |
| M4 | M3 with hard layer assignment |
| M5 | M3 without L-BFGS refinement |

The earlier data-only and data-plus-PDE variants are not included.

The supplied 30-seed supplementary ensemble used 4,000 PDE collocation points per run. Its tables and figures use the `multiseed_30_` filename prefix. The main single-run configurations use 8,000 points; comparisons across those settings should therefore be interpreted with care.

## Input format

Inputs may be `.xlsx`, `.xls`, `.csv`, or `.txt`. The default columns are:

| Column | Meaning |
| --- | --- |
| `Depth [L]` | Depth coordinate in cm |
| `Time [Day]` | Elapsed time in days |
| `Moisture [-]` | Volumetric water content |

Missing input files raise `FileNotFoundError`; the code never creates random fallback observations.

## Outputs

Each run writes to `results/<experiment_name>/`:

```text
config_used.yaml
metadata.json
model.pt
tables/
  predictions.csv
  learned_vg_parameters.csv
  training_log.csv
  metrics.json
figures/
  vg_curves_<N>_layers.png
  water_content_reconstruction.png
```

Generated checkpoints, results, and figures are ignored by Git by default.

## Interpretation notes

- With `validation.method: none`, all observations are used for training. Reported water-content metrics are reconstruction metrics, not independent prediction metrics.
- The training conductivity loss uses the natural logarithm; the reported hydraulic-function metric uses `log10 K(h)`.
- L-BFGS is a final optimization stage and does not establish parameter uniqueness.
- Accurate water-content reconstruction does not by itself demonstrate identifiability of pressure head, conductivity, or layer-specific VG-Mualem parameters.

## Tests

```bash
pytest
```

GitHub Actions also runs the unit tests and CPU smoke training on pushes and pull requests.

## Citation and license

Citation metadata are provided in [CITATION.cff](CITATION.cff). The source code is released under the [MIT License](LICENSE).
