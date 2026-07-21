from pathlib import Path

import yaml

from experiments.run_ablation import ABLATIONS
from experiments.run_multiseed import resolve_seeds
from softvg_pinn.config import load_config


EXPECTED_SCENARIOS = {
    "A1": ("A infiltration", "Baseline scenario"),
    "A2": ("A infiltration", "Weak infiltration"),
    "A3": ("A infiltration", "Forced infiltration"),
    "A4": ("A infiltration", "Super infiltration"),
    "A5": ("A infiltration", "Single heavy rainfall"),
    "A6": ("A infiltration", "Multiple strong pulses"),
    "B1": ("B initial condition", "Wet initial conditions"),
    "B2": ("B initial condition", "Baseline scenario"),
    "B3": ("B initial condition", "Dry initial conditions"),
    "B4": ("B initial condition", "Layered initial conditions"),
    "C1": ("C observation duration", "30 d simulation"),
    "C2": ("C observation duration", "Baseline scenario"),
    "C3": ("C observation duration", "200 d simulation"),
    "D1": ("D multilayer structure", "Two-layer Silt/Sand"),
    "D2": ("D multilayer structure", "Baseline scenario"),
    "D3": ("D multilayer structure", "Four-layer structure"),
    "D4": ("D multilayer structure", "Five-layer structure"),
    "E1": ("E texture arrangement", "Baseline scenario"),
    "E2": ("E texture arrangement", "Upper layer Loam"),
    "E3": ("E texture arrangement", "Upper layer Clay Loam"),
    "E4": ("E texture arrangement", "Middle layer Loamy Sand"),
    "E5": ("E texture arrangement", "Lower layer Loam"),
    "E6": ("E texture arrangement", "Sand surface layer"),
    "E7": ("E texture arrangement", "Sand bottom layer"),
    "E8": ("E texture arrangement", "Medium-low water-conducting combination"),
}


def _scenario_configs():
    configs = {}
    for path in Path("configs/scenarios").glob("*.yaml"):
        raw = yaml.safe_load(path.read_text(encoding="utf-8"))
        configs[raw["metadata"]["scenario_id"]] = (path, raw)
    return configs


def test_scenario_inventory_matches_manuscript():
    configs = _scenario_configs()
    assert set(configs) == set(EXPECTED_SCENARIOS)

    for scenario_id, (path, raw) in configs.items():
        expected_group, expected_description = EXPECTED_SCENARIOS[scenario_id]
        assert raw["metadata"]["scenario_group"] == expected_group
        assert raw["metadata"]["scenario_description"] == expected_description
        assert raw["mask_type"] == "soft"
        assert raw["metadata"]["observation_depths_cm_positive_downward"][0] == 0
        assert (Path(raw["data_path"])).is_file(), f"Missing data for {path}"


def test_reference_scenarios_share_the_paper_baseline():
    configs = _scenario_configs()
    baseline_ids = ["A1", "B2", "C2", "D2", "E1"]
    data_paths = {configs[scenario_id][1]["data_path"] for scenario_id in baseline_ids}
    assert data_paths == {"data/synthetic/baseline_a1_b2_c2_d2_e1.xlsx"}


def test_d_and_e_groups_match_manuscript_layers():
    configs = _scenario_configs()
    assert [len(configs[f"D{i}"][1]["layers"]) for i in range(1, 5)] == [2, 3, 4, 5]

    expected_e_soils = {
        "E1": ["Silt", "Sand", "Sandy Loam"],
        "E2": ["Loam", "Sand", "Sandy Loam"],
        "E3": ["Clay Loam", "Sand", "Sandy Loam"],
        "E4": ["Silt", "Loamy Sand", "Sandy Loam"],
        "E5": ["Silt", "Sand", "Loam"],
        "E6": ["Sand", "Silt", "Sandy Loam"],
        "E7": ["Silt", "Sandy Loam", "Sand"],
        "E8": ["Loam", "Silt Loam", "Sandy Clay Loam"],
    }
    for scenario_id, soils in expected_e_soils.items():
        assert [layer["soil"] for layer in configs[scenario_id][1]["layers"]] == soils


def test_ablation_inventory_matches_manuscript():
    assert list(ABLATIONS) == [
        "M1_data_vg",
        "M2_data_vg_pde",
        "M3_full",
        "M4_hard_layer_assignment",
        "M5_no_lbfgs",
    ]
    assert ABLATIONS["M1_data_vg"]["use_pde"] is False
    assert ABLATIONS["M3_full"]["prior"] == 1.0e-3
    assert ABLATIONS["M4_hard_layer_assignment"]["mask_type"] == "hard"
    assert ABLATIONS["M5_no_lbfgs"]["use_lbfgs"] is False


def test_multiseed_config_and_results_match_manuscript():
    config = load_config("configs/multiseed_30.yaml")
    assert config.n_collocation == 4000
    assert resolve_seeds(config) == list(range(1, 31))
    assert config.metadata["multiseed"]["seed_count"] == 30
    assert config.metadata["multiseed"]["collocation_points_per_run"] == 4000

    with Path("supplementary/multiseed_30_raw_results.csv").open(
        "r", encoding="utf-8"
    ) as handle:
        import csv

        rows = list(csv.DictReader(handle))

    assert [int(row["seed"]) for row in rows] == list(range(1, 31))
    assert {int(row["n_pde"]) for row in rows} == {4000}
