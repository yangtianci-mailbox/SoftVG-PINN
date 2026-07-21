"""Run the manuscript's random-seed ensemble.

Example:
    python experiments/run_multiseed.py --config configs/multiseed_30.yaml
"""
from __future__ import annotations

from pathlib import Path
import sys
from typing import Optional, Sequence

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from softvg_pinn.config import load_config
from softvg_pinn.train import train_model


def resolve_seeds(config, override: Optional[Sequence[int]] = None) -> list[int]:
    """Resolve seeds from the CLI or the config's metadata.multiseed block."""
    if override is not None:
        raw_seeds = list(override)
    else:
        settings = config.metadata.get("multiseed", {})
        raw_seeds = settings.get("seeds")
        if raw_seeds is None:
            raise ValueError(
                "No seeds supplied. Add metadata.multiseed.seeds to the config "
                "or pass --seeds on the command line."
            )
        expected_count = settings.get("seed_count")
        if expected_count is not None and int(expected_count) != len(raw_seeds):
            raise ValueError(
                "metadata.multiseed.seed_count does not match the configured seed list."
            )

    seeds = [int(seed) for seed in raw_seeds]
    if not seeds:
        raise ValueError("At least one random seed is required.")
    if len(seeds) != len(set(seeds)):
        raise ValueError("Random seeds must be unique.")
    return seeds


def main() -> None:
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument("--config", required=True)
    parser.add_argument(
        "--seeds",
        nargs="+",
        type=int,
        default=None,
        help="Optional seed override; defaults to metadata.multiseed.seeds in the config.",
    )
    parser.add_argument("--device", default=None)
    args = parser.parse_args()

    base_cfg = load_config(args.config)
    seeds = resolve_seeds(base_cfg, args.seeds)
    rows = []
    for seed in seeds:
        cfg = load_config(args.config)
        cfg.seed = seed
        cfg.experiment_name = f"{cfg.experiment_name}/seed_{seed:03d}"
        if args.device is not None:
            cfg.device = args.device
        result = train_model(cfg)
        metrics = result["metrics"]
        row = {
            "seed": seed,
            "metric_context": metrics["metric_context"],
            "train_rmse": metrics["train_theta"]["rmse"],
            "train_mae": metrics["train_theta"]["mae"],
            "train_r2": metrics["train_theta"]["r2"],
            "eval_rmse": metrics["eval_theta"]["rmse"],
            "eval_mae": metrics["eval_theta"]["mae"],
            "eval_r2": metrics["eval_theta"]["r2"],
            "n_collocation": cfg.n_collocation,
            "stage1_epochs": cfg.stage1_epochs,
            "stage2_epochs": cfg.stage2_epochs,
            "lbfgs_max_iter": cfg.lbfgs_max_iter,
        }
        rows.append(row)

    summary = pd.DataFrame(rows)
    out_dir = Path(base_cfg.output_dir) / base_cfg.experiment_name / "multiseed_summary"
    out_dir.mkdir(parents=True, exist_ok=True)
    summary.to_csv(out_dir / "multiseed_metrics.csv", index=False)
    summary.describe().to_csv(out_dir / "multiseed_metrics_describe.csv")
    print(summary)


if __name__ == "__main__":
    main()
