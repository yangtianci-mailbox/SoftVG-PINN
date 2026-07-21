# Synthetic HYDRUS-1D benchmark data

All workbooks in this directory are synthetic HYDRUS-1D outputs. They contain the columns used by the training loader, including depth, time, and volumetric water content.

The baseline scenario identifiers A1, B2, C2, D2, and E1 are scientifically equivalent and therefore share `baseline_a1_b2_c2_d2_e1.xlsx`. Other filenames combine the manuscript scenario identifier with a short human-readable description and match the corresponding file in `configs/scenarios/`.

The D group contains only the multilayer cases D1-D4. The former homogeneous one-layer workbook is excluded, consistent with the manuscript.

Measured soil-column data are not stored in this directory or elsewhere in the public repository.
