# Data directory

## Public contents

- `example/`: a small synthetic CSV used by the CPU smoke test.
- `synthetic/`: public HYDRUS-1D benchmark workbooks used by the ready-to-run scenario configs.
- `raw/`: intentionally empty and ignored except for its README.
- `generated/`: expected location for locally generated noise and sparse-observation inputs; ignored by Git.

Measured Ningxia soil-column data and field-derived outputs are not part of this repository. See `../DATA_AVAILABILITY.md`.

## Expected columns

- `Depth [L]`: depth in cm.
- `Time [Day]`: elapsed time in days.
- `Moisture [-]`: volumetric water content.

Set `depth_positive_downward: true` when source depths are positive downward. The loader converts them to the model convention, where the soil surface is zero and depth is negative.

