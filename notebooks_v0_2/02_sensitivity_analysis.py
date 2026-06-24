"""Sensitivity analysis for Unite 137 v0.2 toy model.

The script scans epsilon and delta thresholds to understand when the
admissible region fragments into several connected components ("Mondres").

Scientific caution:
- This remains a toy model with theta=(alpha, alpha_G).
- Toy indicators are not physical laws.
- Connected components found here are not evidence for physical universes,
  physical passages, or parallel-world ontology.
"""

from __future__ import annotations

import json
import os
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

EPSILON_VALUES = [0.50, 0.60, 0.70, 0.80, 0.90]
DELTA_VALUES = [0.02, 0.05, 0.08, 0.10, 0.15, 0.20]
MAX_DELTA = max(DELTA_VALUES)


def clip01(values: np.ndarray | float) -> np.ndarray | float:
    return np.clip(values, 0.0, 1.0)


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
    kappa = (i_a + i_s + i_p) / 3.0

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
            "kappa": kappa,
        }
    )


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


def collect_candidate_edges(admissible: pd.DataFrame) -> list[tuple[int, int, float]]:
    """Collect all admissible edges with distance <= MAX_DELTA once per epsilon.

    This avoids recomputing every pair separately for each delta value.
    """
    ids = admissible["model_id"].to_numpy(dtype=int)
    obs = admissible[["I_a", "I_s", "I_p"]].to_numpy(dtype=float)
    edges: list[tuple[int, int, float]] = []

    for local_i, model_id in enumerate(ids):
        if local_i + 1 >= len(ids):
            continue
        distances = np.mean(np.abs(obs[local_i + 1 :] - obs[local_i]), axis=1)
        neighbor_offsets = np.flatnonzero(distances <= MAX_DELTA)
        for offset in neighbor_offsets:
            j = local_i + 1 + int(offset)
            edges.append((int(model_id), int(ids[j]), float(distances[offset])))
    return edges


def metrics_for_delta(ids: np.ndarray, candidate_edges: list[tuple[int, int, float]], delta: float) -> dict:
    uf = UnionFind(int(model_id) for model_id in ids)
    edge_count = 0
    for left, right, distance in candidate_edges:
        if distance <= delta:
            uf.union(left, right)
            edge_count += 1

    sizes = uf.component_sizes()
    n_mondres = len(sizes)
    largest = max(sizes) if sizes else 0
    mean_size = float(np.mean(sizes)) if sizes else 0.0
    n_gt_10 = int(sum(size > 10 for size in sizes))
    return {
        "n_edges": int(edge_count),
        "n_mondres": int(n_mondres),
        "largest_mondre_size": int(largest),
        "mean_mondre_size": mean_size,
        "n_mondres_size_gt_10": n_gt_10,
    }


def run_sensitivity(models: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for epsilon in EPSILON_VALUES:
        admissible = models[models["kappa"] >= epsilon].copy()
        ids = admissible["model_id"].to_numpy(dtype=int)
        candidate_edges = collect_candidate_edges(admissible) if len(admissible) else []

        for delta in DELTA_VALUES:
            metrics = metrics_for_delta(ids, candidate_edges, delta) if len(ids) else {
                "n_edges": 0,
                "n_mondres": 0,
                "largest_mondre_size": 0,
                "mean_mondre_size": 0.0,
                "n_mondres_size_gt_10": 0,
            }
            rows.append(
                {
                    "epsilon": epsilon,
                    "delta": delta,
                    "n_admissible_models": int(len(admissible)),
                    **metrics,
                }
            )
    return pd.DataFrame(rows)


def save_heatmap(results: pd.DataFrame) -> None:
    pivot = results.pivot(index="epsilon", columns="delta", values="n_mondres")
    fig, ax = plt.subplots(figsize=(9, 5.5))
    image = ax.imshow(pivot.to_numpy(), origin="lower", aspect="auto", cmap="magma")
    ax.set_xticks(np.arange(len(pivot.columns)))
    ax.set_xticklabels([f"{value:.2f}" for value in pivot.columns])
    ax.set_yticks(np.arange(len(pivot.index)))
    ax.set_yticklabels([f"{value:.2f}" for value in pivot.index])
    ax.set_xlabel("delta")
    ax.set_ylabel("epsilon")
    ax.set_title("Unite 137 v0.2 -- nombre de Mondres selon epsilon et delta")
    fig.colorbar(image, ax=ax, label="nombre de Mondres")

    for y_idx, epsilon in enumerate(pivot.index):
        for x_idx, delta in enumerate(pivot.columns):
            value = int(pivot.loc[epsilon, delta])
            text_color = "white" if value > pivot.to_numpy().max() / 2 else "black"
            ax.text(x_idx, y_idx, str(value), ha="center", va="center", color=text_color, fontsize=9)

    fig.tight_layout()
    fig.savefig(OUTPUT_DIR / "sensitivity_heatmap_mondres.png", dpi=180)
    plt.close(fig)


def build_summary(results: pd.DataFrame) -> dict:
    fragmented = results[results["n_mondres"] > 1].copy()
    permissive = results[results["n_mondres"] == 1].copy()
    strict = results[results["n_admissible_models"] <= 100].copy()

    max_row = results.sort_values(["n_mondres", "epsilon", "delta"], ascending=[False, True, True]).iloc[0]
    interesting = results[
        (results["n_mondres"] > 1)
        & (results["n_mondres_size_gt_10"] > 1)
        & (results["n_admissible_models"] >= 100)
    ].copy()

    return {
        "project": "Unite 137",
        "version": "v0.2",
        "analysis": "sensitivity scan over epsilon and delta",
        "scientific_warning": (
            "This is a toy-model graph analysis. It does not prove physical universes, "
            "physical Mondres, or passages between worlds."
        ),
        "epsilon_values": EPSILON_VALUES,
        "delta_values": DELTA_VALUES,
        "grid": {
            "n_alpha": N_ALPHA,
            "n_alpha_G": N_ALPHA_G,
            "n_models": int(N_ALPHA * N_ALPHA_G),
            "alpha_decades": list(ALPHA_DECADES),
            "alpha_G_decades": list(ALPHA_G_DECADES),
        },
        "toy_indicator_widths": {"A": A_WIDTH, "G": G_WIDTH, "B": B_WIDTH},
        "n_parameter_combinations": int(len(results)),
        "max_n_mondres": int(results["n_mondres"].max()),
        "max_n_mondres_case": {
            "epsilon": float(max_row["epsilon"]),
            "delta": float(max_row["delta"]),
            "n_admissible_models": int(max_row["n_admissible_models"]),
            "n_edges": int(max_row["n_edges"]),
            "n_mondres": int(max_row["n_mondres"]),
            "largest_mondre_size": int(max_row["largest_mondre_size"]),
            "mean_mondre_size": float(max_row["mean_mondre_size"]),
            "n_mondres_size_gt_10": int(max_row["n_mondres_size_gt_10"]),
        },
        "n_fragmented_cases": int(len(fragmented)),
        "n_single_mondre_cases": int(len(permissive)),
        "n_strict_low_admissible_cases_le_100": int(len(strict)),
        "interesting_cases_for_v0_3": interesting[
            [
                "epsilon",
                "delta",
                "n_admissible_models",
                "n_edges",
                "n_mondres",
                "largest_mondre_size",
                "mean_mondre_size",
                "n_mondres_size_gt_10",
            ]
        ].to_dict(orient="records"),
        "outputs": {
            "results_csv": "outputs_v0_2/sensitivity_results.csv",
            "summary_json": "outputs_v0_2/sensitivity_summary.json",
            "heatmap_png": "outputs_v0_2/sensitivity_heatmap_mondres.png",
        },
    }


def main() -> None:
    OUTPUT_DIR.mkdir(exist_ok=True)
    models = generate_models()
    results = run_sensitivity(models)
    results.to_csv(OUTPUT_DIR / "sensitivity_results.csv", index=False)
    save_heatmap(results)
    summary = build_summary(results)
    with (OUTPUT_DIR / "sensitivity_summary.json").open("w", encoding="utf-8") as handle:
        json.dump(summary, handle, indent=2)
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()

