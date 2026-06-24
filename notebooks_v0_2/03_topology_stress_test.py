"""Topology stress test for Unite 137 v0.2.

This script compares score definitions, stricter admissibility rules, and
distance choices to see when the toy-model graph fragments into multiple
connected components ("Mondres").

Scientific caution:
- Scope remains theta=(alpha, alpha_G).
- Toy indicators are not physical laws.
- Multiple components here are graph/topology outcomes of a toy model, not
  evidence for physical universes or passages.
"""

from __future__ import annotations

import json
import os
from itertools import product
from pathlib import Path
from typing import Iterable

import numpy as np
import pandas as pd

ROOT_DIR = Path(__file__).resolve().parents[1]
OUTPUT_DIR = ROOT_DIR / "outputs_v0_2"
MPL_CACHE_DIR = OUTPUT_DIR / ".matplotlib_cache"
MPL_CACHE_DIR.mkdir(parents=True, exist_ok=True)
os.environ.setdefault("MPLCONFIGDIR", str(MPL_CACHE_DIR))

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt


ALPHA_INV_0 = 137.035999177
ALPHA_0 = 1.0 / ALPHA_INV_0
ALPHA_G_0 = 5.91e-39

ALPHA_DECADES = (-1.0, 1.0)
ALPHA_G_DECADES = (-3.0, 3.0)
N_ALPHA = 101
N_ALPHA_G = 121

A_WIDTH = 1.0
G_WIDTH = 3.0
B_WIDTH = 1.5

EPSILON_VALUES = [0.50, 0.60, 0.70, 0.80, 0.90, 0.95]
EPSILON_MIN_VALUES = [0.0, 0.2, 0.4, 0.6]
DELTA_VALUES = [0.005, 0.01, 0.02, 0.05, 0.08, 0.10]
MAX_DELTA = max(DELTA_VALUES)

SCORE_COLUMNS = {
    "arithmetic_mean": "kappa_a",
    "geometric_mean": "kappa_g",
    "minimum": "kappa_m",
}

DISTANCE_TYPES = ["observable", "theta_log", "hybrid"]
THETA_NORM_DENOM = float(np.sqrt((ALPHA_DECADES[1] - ALPHA_DECADES[0]) ** 2 + (ALPHA_G_DECADES[1] - ALPHA_G_DECADES[0]) ** 2))


def clip01(values: np.ndarray | float) -> np.ndarray | float:
    return np.clip(values, 0.0, 1.0)


class UnionFind:
    def __init__(self, nodes: Iterable[int]) -> None:
        node_list = list(nodes)
        self.parent = {node: node for node in node_list}
        self.rank = {node: 0 for node in node_list}

    def find(self, node: int) -> int:
        parent = self.parent[node]
        if parent != node:
            self.parent[node] = self.find(parent)
        return self.parent[node]

    def union(self, left: int, right: int) -> None:
        root_left = self.find(left)
        root_right = self.find(right)
        if root_left == root_right:
            return
        rank_left = self.rank[root_left]
        rank_right = self.rank[root_right]
        if rank_left < rank_right:
            self.parent[root_left] = root_right
        elif rank_left > rank_right:
            self.parent[root_right] = root_left
        else:
            self.parent[root_right] = root_left
            self.rank[root_left] += 1

    def component_sizes(self) -> list[int]:
        groups: dict[int, int] = {}
        for node in self.parent:
            root = self.find(node)
            groups[root] = groups.get(root, 0) + 1
        return list(groups.values())

    def component_labels(self) -> dict[int, int]:
        root_to_label: dict[int, int] = {}
        labels: dict[int, int] = {}
        next_label = 1
        for node in self.parent:
            root = self.find(node)
            if root not in root_to_label:
                root_to_label[root] = next_label
                next_label += 1
            labels[node] = root_to_label[root]
        return labels


def generate_models() -> pd.DataFrame:
    x_values = np.linspace(ALPHA_DECADES[0], ALPHA_DECADES[1], N_ALPHA)
    y_values = np.linspace(ALPHA_G_DECADES[0], ALPHA_G_DECADES[1], N_ALPHA_G)
    xx, yy = np.meshgrid(x_values, y_values, indexing="xy")

    x = xx.ravel()
    y = yy.ravel()
    alpha = ALPHA_0 * np.power(10.0, x)
    alpha_g = ALPHA_G_0 * np.power(10.0, y)

    i_a = clip01(1.0 - np.abs(x) / A_WIDTH)
    i_s = clip01(1.0 - np.abs(y) / G_WIDTH)
    radius = np.sqrt((x / A_WIDTH) ** 2 + (y / G_WIDTH) ** 2)
    i_p = clip01(1.0 - radius / B_WIDTH)
    stacked = np.vstack([i_a, i_s, i_p])

    kappa_a = np.mean(stacked, axis=0)
    kappa_g = np.cbrt(i_a * i_s * i_p)
    kappa_m = np.min(stacked, axis=0)

    return pd.DataFrame(
        {
            "model_id": np.arange(x.size, dtype=int),
            "alpha": alpha,
            "alpha_G": alpha_g,
            "x": x,
            "y": y,
            "I_a": i_a,
            "I_s": i_s,
            "I_p": i_p,
            "min_indicator": kappa_m,
            "kappa_a": kappa_a,
            "kappa_g": kappa_g,
            "kappa_m": kappa_m,
        }
    )


def distance_values(distance_type: str, left_obs: np.ndarray, right_obs: np.ndarray, left_xy: np.ndarray, right_xy: np.ndarray) -> np.ndarray:
    if distance_type == "observable":
        return np.mean(np.abs(right_obs - left_obs), axis=1)
    if distance_type == "theta_log":
        return np.sqrt(np.sum((right_xy - left_xy) ** 2, axis=1))
    if distance_type == "hybrid":
        d_obs = np.mean(np.abs(right_obs - left_obs), axis=1)
        d_theta_norm = np.sqrt(np.sum((right_xy - left_xy) ** 2, axis=1)) / THETA_NORM_DENOM
        return 0.5 * d_obs + 0.5 * d_theta_norm
    raise ValueError(f"Unknown distance type: {distance_type}")


def collect_edges(base: pd.DataFrame, distance_type: str) -> list[tuple[int, int, float]]:
    ids = base["model_id"].to_numpy(dtype=int)
    obs = base[["I_a", "I_s", "I_p"]].to_numpy(dtype=float)
    xy = base[["x", "y"]].to_numpy(dtype=float)
    edges: list[tuple[int, int, float]] = []

    for local_i, model_id in enumerate(ids):
        if local_i + 1 >= len(ids):
            continue
        distances = distance_values(distance_type, obs[local_i], obs[local_i + 1 :], xy[local_i], xy[local_i + 1 :])
        neighbor_offsets = np.flatnonzero(distances <= MAX_DELTA)
        for offset in neighbor_offsets:
            j = local_i + 1 + int(offset)
            edges.append((int(model_id), int(ids[j]), float(distances[offset])))
    return edges


def compute_metrics(ids: np.ndarray, edges: list[tuple[int, int, float]], delta: float) -> dict:
    uf = UnionFind(int(model_id) for model_id in ids)
    edge_count = 0
    id_set = set(int(model_id) for model_id in ids)
    for left, right, distance in edges:
        if distance <= delta and left in id_set and right in id_set:
            uf.union(left, right)
            edge_count += 1

    sizes = uf.component_sizes()
    sizes_array = np.array(sizes, dtype=int) if sizes else np.array([], dtype=int)
    return {
        "n_edges": int(edge_count),
        "n_mondres": int(len(sizes)),
        "largest_mondre_size": int(sizes_array.max()) if len(sizes_array) else 0,
        "mean_mondre_size": float(sizes_array.mean()) if len(sizes_array) else 0.0,
        "median_mondre_size": float(np.median(sizes_array)) if len(sizes_array) else 0.0,
        "n_mondres_size_gt_10": int(np.sum(sizes_array > 10)) if len(sizes_array) else 0,
        "n_singletons": int(np.sum(sizes_array == 1)) if len(sizes_array) else 0,
    }


def component_labels_for_case(ids: np.ndarray, edges: list[tuple[int, int, float]], delta: float) -> dict[int, int]:
    uf = UnionFind(int(model_id) for model_id in ids)
    id_set = set(int(model_id) for model_id in ids)
    for left, right, distance in edges:
        if distance <= delta and left in id_set and right in id_set:
            uf.union(left, right)
    return uf.component_labels()


def run_stress_test(models: pd.DataFrame) -> tuple[pd.DataFrame, dict]:
    rows = []
    edge_cache: dict[tuple[str, float, str], list[tuple[int, int, float]]] = {}

    for score_name, score_col in SCORE_COLUMNS.items():
        for epsilon_min in EPSILON_MIN_VALUES:
            base = models[(models[score_col] >= min(EPSILON_VALUES)) & (models["min_indicator"] >= epsilon_min)].copy()

            for distance_type in DISTANCE_TYPES:
                cache_key = (score_name, epsilon_min, distance_type)
                edge_cache[cache_key] = collect_edges(base, distance_type) if len(base) else []

                for epsilon in EPSILON_VALUES:
                    admissible = base[base[score_col] >= epsilon].copy()
                    ids = admissible["model_id"].to_numpy(dtype=int)

                    for delta in DELTA_VALUES:
                        metrics = compute_metrics(ids, edge_cache[cache_key], delta) if len(ids) else {
                            "n_edges": 0,
                            "n_mondres": 0,
                            "largest_mondre_size": 0,
                            "mean_mondre_size": 0.0,
                            "median_mondre_size": 0.0,
                            "n_mondres_size_gt_10": 0,
                            "n_singletons": 0,
                        }
                        rows.append(
                            {
                                "score_name": score_name,
                                "score_column": score_col,
                                "epsilon_min": epsilon_min,
                                "distance_type": distance_type,
                                "epsilon": epsilon,
                                "delta": delta,
                                "n_admissible_models": int(len(admissible)),
                                **metrics,
                            }
                        )

    results = pd.DataFrame(rows)
    return results, edge_cache


def select_heatmap_case(results: pd.DataFrame) -> dict:
    sorted_results = results.sort_values(
        ["n_mondres_size_gt_10", "n_mondres", "largest_mondre_size"],
        ascending=[False, False, False],
    )
    selected = sorted_results.iloc[0]
    return {
        "score_name": str(selected["score_name"]),
        "epsilon_min": float(selected["epsilon_min"]),
        "distance_type": str(selected["distance_type"]),
    }


def save_heatmaps(results: pd.DataFrame, case: dict) -> None:
    subset = results[
        (results["score_name"] == case["score_name"])
        & (results["epsilon_min"] == case["epsilon_min"])
        & (results["distance_type"] == case["distance_type"])
    ].copy()

    for value_column, output_name, title_suffix in [
        ("n_mondres", "topology_heatmap_components.png", "nombre de Mondres"),
        ("largest_mondre_size", "topology_heatmap_largest_component.png", "taille du plus grand Mondre"),
    ]:
        pivot = subset.pivot(index="epsilon", columns="delta", values=value_column)
        fig, ax = plt.subplots(figsize=(9, 5.5))
        image = ax.imshow(pivot.to_numpy(), origin="lower", aspect="auto", cmap="viridis")
        ax.set_xticks(np.arange(len(pivot.columns)))
        ax.set_xticklabels([f"{value:.3f}" for value in pivot.columns], rotation=30)
        ax.set_yticks(np.arange(len(pivot.index)))
        ax.set_yticklabels([f"{value:.2f}" for value in pivot.index])
        ax.set_xlabel("delta")
        ax.set_ylabel("epsilon")
        ax.set_title(
            f"{title_suffix} | score={case['score_name']}, "
            f"eps_min={case['epsilon_min']}, distance={case['distance_type']}"
        )
        fig.colorbar(image, ax=ax, label=value_column)
        max_value = float(np.nanmax(pivot.to_numpy())) if pivot.size else 0.0
        for y_idx, epsilon in enumerate(pivot.index):
            for x_idx, delta in enumerate(pivot.columns):
                value = pivot.loc[epsilon, delta]
                text_color = "white" if max_value and value > max_value / 2 else "black"
                ax.text(x_idx, y_idx, f"{int(value)}", ha="center", va="center", color=text_color, fontsize=8)
        fig.tight_layout()
        fig.savefig(OUTPUT_DIR / output_name, dpi=180)
        plt.close(fig)


def save_example_multiple_mondres(models: pd.DataFrame, results: pd.DataFrame, edge_cache: dict) -> dict | None:
    candidates = results[results["n_mondres"] > 1].copy()
    if len(candidates) == 0:
        return None

    candidates = candidates.sort_values(
        ["n_mondres_size_gt_10", "n_mondres", "n_singletons"],
        ascending=[False, False, True],
    )
    case = candidates.iloc[0]
    score_name = str(case["score_name"])
    score_col = str(case["score_column"])
    epsilon_min = float(case["epsilon_min"])
    distance_type = str(case["distance_type"])
    epsilon = float(case["epsilon"])
    delta = float(case["delta"])

    admissible = models[(models[score_col] >= epsilon) & (models["min_indicator"] >= epsilon_min)].copy()
    ids = admissible["model_id"].to_numpy(dtype=int)
    edges = edge_cache[(score_name, epsilon_min, distance_type)]
    labels = component_labels_for_case(ids, edges, delta)
    admissible["mondre_id"] = admissible["model_id"].map(labels)

    fig, ax = plt.subplots(figsize=(9, 7))
    scatter = ax.scatter(
        admissible["x"],
        admissible["y"],
        s=12,
        c=admissible["mondre_id"],
        cmap="tab20",
        linewidths=0,
    )
    ax.axvline(0, color="black", linewidth=0.8, alpha=0.4)
    ax.axhline(0, color="black", linewidth=0.8, alpha=0.4)
    ax.set_xlabel("x = log10(alpha / alpha0)")
    ax.set_ylabel("y = log10(alpha_G / alphaG0)")
    ax.set_title(
        "Exemple de fragmentation topologique\n"
        f"score={score_name}, eps_min={epsilon_min}, distance={distance_type}, "
        f"epsilon={epsilon}, delta={delta}"
    )
    fig.colorbar(scatter, ax=ax, label="mondre_id")
    fig.tight_layout()
    fig.savefig(OUTPUT_DIR / "topology_example_multiple_mondres.png", dpi=180)
    plt.close(fig)

    return {
        "score_name": score_name,
        "epsilon_min": epsilon_min,
        "distance_type": distance_type,
        "epsilon": epsilon,
        "delta": delta,
        "n_admissible_models": int(case["n_admissible_models"]),
        "n_edges": int(case["n_edges"]),
        "n_mondres": int(case["n_mondres"]),
        "largest_mondre_size": int(case["largest_mondre_size"]),
        "mean_mondre_size": float(case["mean_mondre_size"]),
        "n_mondres_size_gt_10": int(case["n_mondres_size_gt_10"]),
        "n_singletons": int(case["n_singletons"]),
        "image": "outputs_v0_2/topology_example_multiple_mondres.png",
    }


def build_summary(results: pd.DataFrame, heatmap_case: dict, example_case: dict | None) -> dict:
    fragmented = results[results["n_mondres"] > 1]
    nontrivial = results[results["n_mondres_size_gt_10"] > 1]
    single = results[results["n_mondres"] == 1]
    max_components = results.sort_values(["n_mondres", "n_mondres_size_gt_10"], ascending=[False, False]).iloc[0]
    baseline = results[
        (results["score_name"] == "arithmetic_mean")
        & (results["epsilon_min"] == 0.0)
        & (results["distance_type"] == "observable")
        & (results["epsilon"] == 0.60)
        & (results["delta"] == 0.10)
    ].iloc[0]

    by_distance = results.groupby("distance_type")["n_mondres"].max().to_dict()
    by_score = results.groupby("score_name")["n_mondres"].max().to_dict()

    return {
        "project": "Unite 137",
        "version": "v0.2",
        "analysis": "topology stress test",
        "scientific_warning": (
            "Toy-model components are not physical proof. Indicators are not physical laws."
        ),
        "score_definitions": {
            "arithmetic_mean": "kappa_a=(I_a+I_s+I_p)/3",
            "geometric_mean": "kappa_g=(I_a I_s I_p)^(1/3)",
            "minimum": "kappa_m=min(I_a,I_s,I_p)",
        },
        "epsilon_values": EPSILON_VALUES,
        "epsilon_min_values": EPSILON_MIN_VALUES,
        "delta_values": DELTA_VALUES,
        "distance_types": DISTANCE_TYPES,
        "theta_norm_denom": THETA_NORM_DENOM,
        "n_parameter_combinations": int(len(results)),
        "baseline_case": {
            "score_name": "arithmetic_mean",
            "epsilon_min": 0.0,
            "distance_type": "observable",
            "epsilon": 0.60,
            "delta": 0.10,
            "n_admissible_models": int(baseline["n_admissible_models"]),
            "n_edges": int(baseline["n_edges"]),
            "n_mondres": int(baseline["n_mondres"]),
            "largest_mondre_size": int(baseline["largest_mondre_size"]),
        },
        "max_components_case": {
            "score_name": str(max_components["score_name"]),
            "epsilon_min": float(max_components["epsilon_min"]),
            "distance_type": str(max_components["distance_type"]),
            "epsilon": float(max_components["epsilon"]),
            "delta": float(max_components["delta"]),
            "n_admissible_models": int(max_components["n_admissible_models"]),
            "n_edges": int(max_components["n_edges"]),
            "n_mondres": int(max_components["n_mondres"]),
            "largest_mondre_size": int(max_components["largest_mondre_size"]),
            "n_mondres_size_gt_10": int(max_components["n_mondres_size_gt_10"]),
            "n_singletons": int(max_components["n_singletons"]),
        },
        "n_fragmented_cases": int(len(fragmented)),
        "n_nontrivial_fragmented_cases_size_gt_10": int(len(nontrivial)),
        "n_single_component_cases": int(len(single)),
        "max_components_by_distance": {key: int(value) for key, value in by_distance.items()},
        "max_components_by_score": {key: int(value) for key, value in by_score.items()},
        "heatmap_case": heatmap_case,
        "example_multiple_mondres_case": example_case,
        "outputs": {
            "results_csv": "outputs_v0_2/topology_stress_results.csv",
            "summary_json": "outputs_v0_2/topology_stress_summary.json",
            "heatmap_components_png": "outputs_v0_2/topology_heatmap_components.png",
            "heatmap_largest_component_png": "outputs_v0_2/topology_heatmap_largest_component.png",
            "example_multiple_mondres_png": (
                "outputs_v0_2/topology_example_multiple_mondres.png" if example_case else None
            ),
        },
    }


def main() -> None:
    OUTPUT_DIR.mkdir(exist_ok=True)
    models = generate_models()
    results, edge_cache = run_stress_test(models)
    results.to_csv(OUTPUT_DIR / "topology_stress_results.csv", index=False)
    heatmap_case = select_heatmap_case(results)
    save_heatmaps(results, heatmap_case)
    example_case = save_example_multiple_mondres(models, results, edge_cache)
    summary = build_summary(results, heatmap_case, example_case)
    with (OUTPUT_DIR / "topology_stress_summary.json").open("w", encoding="utf-8") as handle:
        json.dump(summary, handle, indent=2)
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()

