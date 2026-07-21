"""Run the five manuscript ablation variants from one base config."""
from __future__ import annotations

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from softvg_pinn.config import load_config
from softvg_pinn.train import train_model


# Manuscript Table 3:
# M1 = L_data + L_VG
# M2 = M1 + L_PDE
# M3 = complete SoftVG-PINN with L_prior
# M4 = M3 with hard layer assignment
# M5 = M3 without L-BFGS refinement
ABLATIONS = {
    "M1_data_vg": {
        "vg": 10.0,
        "prior": 0.0,
        "use_pde": False,
        "mask_type": "soft",
        "use_lbfgs": True,
    },
    "M2_data_vg_pde": {
        "vg": 10.0,
        "prior": 0.0,
        "use_pde": True,
        "mask_type": "soft",
        "use_lbfgs": True,
    },
    "M3_full": {
        "vg": 10.0,
        "prior": 1.0e-3,
        "use_pde": True,
        "mask_type": "soft",
        "use_lbfgs": True,
    },
    "M4_hard_layer_assignment": {
        "vg": 10.0,
        "prior": 1.0e-3,
        "use_pde": True,
        "mask_type": "hard",
        "use_lbfgs": True,
    },
    "M5_no_lbfgs": {
        "vg": 10.0,
        "prior": 1.0e-3,
        "use_pde": True,
        "mask_type": "soft",
        "use_lbfgs": False,
    },
}


def main() -> None:
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument("--config", required=True)
    parser.add_argument("--device", default=None)
    args = parser.parse_args()

    for name, options in ABLATIONS.items():
        cfg = load_config(args.config)
        cfg.experiment_name = f"ablation/{name}"
        if args.device is not None:
            cfg.device = args.device

        cfg.loss_weights.vg = options["vg"]
        cfg.loss_weights.prior = options["prior"]
        cfg.loss_weights.pde = 0.01 if options["use_pde"] else 0.0
        cfg.mask_type = options["mask_type"]
        cfg.use_lbfgs = options["use_lbfgs"]

        if not options["use_pde"]:
            # Stage 2 uses the scheduled PDE weights directly, so both ends of
            # the schedule must be zero to reproduce manuscript variant M1.
            cfg.pde_weight_start = 0.0
            cfg.pde_weight_end = 0.0

        train_model(cfg)


if __name__ == "__main__":
    main()
