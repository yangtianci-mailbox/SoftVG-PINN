# HYDRUS-1D scenario settings

These settings follow the controlled numerical benchmark described in the manuscript. The public YAML files are under `configs/scenarios/`.

## Common reference configuration

The common baseline is:

```text
A1 = B2 = C2 = D2 = E1
```

The combined reference identifier is `A1.B2.C2.D2.E1`.

| Component | Setting |
| --- | --- |
| Software | HYDRUS-1D |
| Process | Water Flow |
| Governing equation | One-dimensional Richards equation |
| Hydraulic model | van Genuchten-Mualem |
| Profile | 0-400 cm; 1 cm spatial grid |
| Reference layers | Silt (0-50 cm), Sand (50-150 cm), Sandy Loam (150-400 cm) |
| Upper boundary | Atmospheric boundary with surface layer |
| Lower boundary | Free drainage |
| Initial pressure head | Uniform -300 cm |
| Observation period | 100 d |
| Reference rainfall | 1.0 cm d^-1 during days 1-2, 21-22, 41-42, 61-62, and 81-82 |
| Observation depths | 0, 10, 20, 30, 40, 60, 80, 100, 120, 140, 160, 260, and 380 cm |
| Excluded processes | Evaporation, transpiration, root uptake, hysteresis, heat transport, and solute transport |

## Reference VG-Mualem parameters

| Soil | theta_r | theta_s | alpha (cm^-1) | n | Ks (cm d^-1) | l |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Silt | 0.034 | 0.460 | 0.016 | 1.37 | 6.0 | 0.5 |
| Sand | 0.045 | 0.430 | 0.145 | 2.68 | 712.8 | 0.5 |
| Sandy Loam | 0.065 | 0.410 | 0.075 | 1.89 | 106.1 | 0.5 |
| Loam | 0.078 | 0.430 | 0.036 | 1.56 | 24.96 | 0.5 |
| Loamy Sand | 0.057 | 0.410 | 0.124 | 2.28 | 350.2 | 0.5 |
| Clay Loam | 0.095 | 0.410 | 0.019 | 1.31 | 6.24 | 0.5 |
| Silt Loam | 0.067 | 0.450 | 0.020 | 1.41 | 10.8 | 0.5 |
| Sandy Clay Loam | 0.100 | 0.390 | 0.059 | 1.48 | 31.44 | 0.5 |

## A group: infiltration forcing

| Scenario | Meaning | Rainfall schedule | Intensity (cm d^-1) |
| --- | --- | --- | ---: |
| A1 | Baseline scenario | Days 1-2, 21-22, 41-42, 61-62, 81-82 | 1.0 |
| A2 | Weak infiltration | Same as A1 | 0.5 |
| A3 | Forced infiltration | Same as A1 | 2.0 |
| A4 | Super infiltration | Same as A1 | 4.0 |
| A5 | Single heavy rainfall | Days 20-21 | 10.0 |
| A6 | Multiple strong pulses | Days 10-11, 30-31, 50-51, 70-71, 90-91 | 5.0 |

## B group: initial condition

| Scenario | 0-50 cm | 50-150 cm | 150-400 cm |
| --- | ---: | ---: | ---: |
| B1 | -100 cm | -100 cm | -100 cm |
| B2 | -300 cm | -300 cm | -300 cm |
| B3 | -1000 cm | -1000 cm | -1000 cm |
| B4 | -100 cm | -500 cm | -800 cm |

## C group: observation duration

The profile, initial condition, and forcing follow the reference configuration.

| Scenario | Meaning | Final time |
| --- | --- | ---: |
| C1 | 30 d simulation | 30 d |
| C2 | Baseline scenario | 100 d |
| C3 | 200 d simulation | 200 d |

## D group: multilayer structure

The homogeneous single-layer case is excluded because it does not test hydraulic-function identification in a multilayer heterogeneous profile.

| Scenario | Layers | Layer sequence and depth intervals |
| --- | ---: | --- |
| D1 | 2 | Silt (0-50 cm) / Sand (50-400 cm) |
| D2 | 3 | Silt (0-50 cm) / Sand (50-150 cm) / Sandy Loam (150-400 cm) |
| D3 | 4 | Silt (0-50 cm) / Loam (50-100 cm) / Sand (100-200 cm) / Sandy Loam (200-400 cm) |
| D4 | 5 | Silt (0-40 cm) / Loam (40-100 cm) / Sand (100-160 cm) / Sandy Loam (160-260 cm) / Clay Loam (260-400 cm) |

## E group: texture arrangement

All E scenarios use the three depth intervals 0-50, 50-150, and 150-400 cm.

| Scenario | 0-50 cm | 50-150 cm | 150-400 cm |
| --- | --- | --- | --- |
| E1 | Silt | Sand | Sandy Loam |
| E2 | Loam | Sand | Sandy Loam |
| E3 | Clay Loam | Sand | Sandy Loam |
| E4 | Silt | Loamy Sand | Sandy Loam |
| E5 | Silt | Sand | Loam |
| E6 | Sand | Silt | Sandy Loam |
| E7 | Silt | Sandy Loam | Sand |
| E8 | Loam | Silt Loam | Sandy Clay Loam |

## Manuscript ablation variants

| Variant | Definition |
| --- | --- |
| M1 | L_data + L_VG |
| M2 | M1 + L_PDE |
| M3 | Complete SoftVG-PINN with L_prior |
| M4 | M3 with hard layer assignment |
| M5 | M3 without L-BFGS refinement |

The earlier data-only and data-plus-PDE variants are not part of the manuscript ablation because they do not define layer-specific VG-Mualem hydraulic functions.

## Noise and sparse observations

- Noise datasets are generated from the reference configuration with 0%, 1%, 3%, 5%, and 10% Gaussian observational noise.
- Sparse-observation templates retain the depth subsets documented in `configs/templates/`.

