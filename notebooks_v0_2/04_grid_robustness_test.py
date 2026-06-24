"""Grid robustness test for Unite 137 v0.2 topology fragments.

This script checks whether the multiple Mondres observed in the topology
stress test are stable across grid resolutions or mostly caused by
discretization.

Scientific caution:
- Scope remains theta=(alpha, alpha_G).
- Toy indicators are not physical laws.
- Components are graph components in a toy model, not real universes.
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

A_WIDTH = 1.0
G_WIDTH = 3.0
B_WIDTH = 1.5

GRID_RESOLUTIONS = [(51, 61), (101, 121), (151, 181), (201, 241)]
THETA_DELTAS = [0.02, 0.03, 0.04, 0.05, 0.06, 0.08, 0.10]
GRID_DELTAS = [1.01, 1.5, 2.0, 3.0]

REFERENCE_SCORE = "arithmetic_mean"
REFERENCE_EPSILON_MIN = 0.0
REFERENCE_EPSILON = 0.50
REFERENCE_DELTA = 0.05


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


def clip01(values: np.ndarray | float) -> np.ndarray | float:
    return np.clip(values, 0.0, 1.0)


def generate_models(n_alpha: int, n_alpha_g: int) -> tuple[pd.DataFrame, float, float]:
    x_values = np.linspace(ALPHA_DECADES[0], ALPHA_DECADES[1], n_alpha)
    y_values = np.linspace(ALPHA_G_DECADES[0], ALPHA_G_DECADES[1], n_alpha_g)
    dx = float(x_values[1] - x_values[0])
    dy = float(y_values[1] - y_values[0])
    xx, yy = np.meshgrid(x_values, y_values, indexing="xy")

    x = xx.ravel()
    y = yy.ravel()
    i_a = clip01(1.0 - np.abs(x) / A_WIDTH)
    i_s = clip01(1.0 - np.abs(y) / G_WIDTH)
    radius = np.sqrt((x / A_WIDTH) ** 2 + (y / G_WIDTH) ** 2)
    i_p = clip01(1.0 - radius / B_WIDTH)
    kappa_a = (i_a + i_s + i_p) / 3.0

    row = np.repeat(np.arange(n_alpha_g, dtype=int), n_alpha)
    col = np.tile(np.arange(n_alpha, dtype=int), n_alpha_g)

    models = pd.DataFrame(
        {
            "model_id": np.arange(x.size, dtype=int),
            "row": row,
            "col": col,
            "x": x,
            "y": y,
            "alpha": ALPHA_0 * np.power(10.0, x),
            "alpha_G": ALPHA_G_0 * np.power(10.0, y),
            "I_a": i_a,
            "I_s": i_s,
            "I_p": i_p,
            "min_indicator": np.minimum(np.minimum(i_a, i_s), i_p),
            "kappa_a": kappa_a,
        }
    )
    return models, dx, dy


def admissible_models(models: pd.DataFrame) -> pd.DataFrame:
    return models[
        (models["kappa_a"] >= REFERENCE_EPSILON)
        & (models["min_indicator"] >= REFERENCE_EPSILON_MIN)
    ].copy()


def offsets_for_threshold(dx: float, dy: float, distance_type: str, delta: float) -> list[tuple[int, int]]:
    offsets: list[tuple[int, int]] = []
    if distance_type == "theta_log":
        max_dc = int(np.floor(delta / dx))
        max_dr = int(np.floor(delta / dy))
        for dr in range(-max_dr, max_dr + 1):
            for dc in range(-max_dc, max_dc + 1):
                if dr == 0 and dc == 0:
                    continue
                distance = np.sqrt((dc * dx) ** 2 + (dr * dy) ** 2)
                if distance <= delta:
                    offsets.append((dr, dc))
    elif distance_type == "grid_normalized":
        max_step = int(np.floor(delta))
        for dr in range(-max_step, max_step + 1):
            for dc in range(-max_step, max_step + 1):
                if dr == 0 and dc == 0:
                    continue
                distance = np.sqrt(dc**2 + dr**2)
                if distance <= delta:
                    offsets.append((dr, dc))
    else:
        raise ValueError(f"Unknown distance type: {distance_type}")

    # Keep only one orientation to avoid duplicate undirected edges.
    return [(dr, dc) for dr, dc in offsets if (dr > 0) or (dr == 0 and dc > 0)]


def metrics_for_case(admissible: pd.DataFrame, n_alpha: int, n_alpha_g: int, dx: float, dy: float, distance_type: str, delta: float) -> tuple[dict, dict[int, int]]:
    ids = admissible["model_id"].to_numpy(dtype=int)
    id_by_cell = {(int(row), int(col)): int(model_id) for row, col, model_id in admissible[["row", "col", "model_id"]].itertuples(index=False)}
    uf = UnionFind(ids)
    edge_count = 0
    offsets = offsets_for_threshold(dx, dy, distance_type, delta)

    for row, col, model_id in admissible[["row", "col", "model_id"]].itertuples(index=False):
        row = int(row)
        col = int(col)
        model_id = int(model_id)
        for dr, dc in offsets:
            neighbor = id_by_cell.get((row + dr, col + dc))
            if neighbor is not None:
                uf.union(model_id, neighbor)
                edge_count += 1

    sizes = np.array(uf.component_sizes(), dtype=int) if len(ids) else np.array([], dtype=int)
    metrics = {
        "n_edges": int(edge_count),
        "n_mondres": int(len(sizes)),
        "n_singletons": int(np.sum(sizes == 1)) if len(sizes) else 0,
        "n_mondres_size_gt_10": int(np.sum(sizes > 10)) if len(sizes) else 0,
        "largest_mondre_size": int(sizes.max()) if len(sizes) else 0,
        "mean_mondre_size": float(sizes.mean()) if len(sizes) else 0.0,
        "median_mondre_size": float(np.median(sizes)) if len(sizes) else 0.0,
        "n_neighbor_offsets": int(len(offsets)),
    }
    return metrics, uf.component_labels()


def classify_case(row: pd.Series) -> str:
    if row["n_mondres"] == 1:
        return "C_region_surconnectee"
    singleton_ratio = row["n_singletons"] / row["n_admissible_models"] if row["n_admissible_models"] else 0.0
    if singleton_ratio > 0.5 or row["n_edges"] == 0 or row["n_mondres"] > 0.5 * row["n_admissible_models"]:
        return "A_artefact_evident"
    if row["n_mondres_size_gt_10"] > 1 and singleton_ratio < 0.1:
        return "B_fragmentation_numerique_interessante"
    return "A_artefact_probable"


def run_grid_tests() -> tuple[pd.DataFrame, dict[tuple[int, int, str, float], pd.DataFrame]]:
    rows = []
    labeled_examples: dict[tuple[int, int, str, float], pd.DataFrame] = {}

    for n_alpha, n_alpha_g in GRID_RESOLUTIONS:
        models, dx, dy = generate_models(n_alpha, n_alpha_g)
        adm = admissible_models(models)

        for distance_type, deltas in [
            ("theta_log", THETA_DELTAS),
            ("grid_normalized", GRID_DELTAS),
        ]:
            for delta in deltas:
                metrics, labels = metrics_for_case(adm, n_alpha, n_alpha_g, dx, dy, distance_type, delta)
                row = {
                    "n_alpha": n_alpha,
                    "n_alpha_G": n_alpha_g,
                    "n_models": int(len(models)),
                    "n_admissible_models": int(len(adm)),
                    "dx": dx,
                    "dy": dy,
                    "score_name": REFERENCE_SCORE,
                    "epsilon": REFERENCE_EPSILON,
                    "epsilon_min": REFERENCE_EPSILON_MIN,
                    "distance_type": distance_type,
                    "delta": delta,
                    **metrics,
                }
                rows.append(row)

                key = (n_alpha, n_alpha_g, distance_type, delta)
                if key in [
                    (51, 61, "theta_log", REFERENCE_DELTA),
                    (101, 121, "theta_log", REFERENCE_DELTA),
                    (201, 241, "theta_log", REFERENCE_DELTA),
                ]:
                    labeled = adm.copy()
                    labeled["mondre_id"] = labeled["model_id"].map(labels)
                    labeled_examples[key] = labeled

    results = pd.DataFrame(rows)
    results["classification"] = results.apply(classify_case, axis=1)
    return results, labeled_examples


def save_line_plot(results: pd.DataFrame, y_col: str, output_name: str, ylabel: str) -> None:
    fig, ax = plt.subplots(figsize=(10, 6))
    for distance_type, marker in [("theta_log", "o"), ("grid_normalized", "s")]:
        subset = results[results["distance_type"] == distance_type]
        for delta in sorted(subset["delta"].unique()):
            part = subset[subset["delta"] == delta].sort_values("n_models")
            label = f"{distance_type}, delta={delta:g}"
            ax.plot(part["n_models"], part[y_col], marker=marker, linewidth=1.5, label=label)
    ax.set_xlabel("nombre total de modeles")
    ax.set_ylabel(ylabel)
    ax.set_title(f"Grid robustness -- {ylabel}")
    ax.grid(True, alpha=0.25)
    ax.legend(fontsize=7, ncol=2)
    fig.tight_layout()
    fig.savefig(OUTPUT_DIR / output_name, dpi=180)
    plt.close(fig)


def save_example_plot(labeled: pd.DataFrame, output_name: str, title: str) -> None:
    fig, ax = plt.subplots(figsize=(8, 6.5))
    scatter = ax.scatter(
        labeled["x"],
        labeled["y"],
        c=labeled["mondre_id"],
        s=10,
        cmap="tab20",
        linewidths=0,
    )
    ax.axvline(0, color="black", linewidth=0.8, alpha=0.4)
    ax.axhline(0, color="black", linewidth=0.8, alpha=0.4)
    ax.set_xlabel("x = log10(alpha / alpha0)")
    ax.set_ylabel("y = log10(alpha_G / alphaG0)")
    ax.set_title(title)
    fig.colorbar(scatter, ax=ax, label="mondre_id")
    fig.tight_layout()
    fig.savefig(OUTPUT_DIR / output_name, dpi=180)
    plt.close(fig)


def build_summary(results: pd.DataFrame) -> dict:
    reference = results[
        (results["n_alpha"] == 101)
        & (results["n_alpha_G"] == 121)
        & (results["distance_type"] == "theta_log")
        & (results["delta"] == REFERENCE_DELTA)
    ].iloc[0]
    high_res_reference = results[
        (results["n_alpha"] == 201)
        & (results["n_alpha_G"] == 241)
        & (results["distance_type"] == "theta_log")
        & (results["delta"] == REFERENCE_DELTA)
    ].iloc[0]

    counts = results["classification"].value_counts().to_dict()
    theta_table = results[results["distance_type"] == "theta_log"][
        ["n_alpha", "n_alpha_G", "delta", "n_admissible_models", "n_edges", "n_mondres", "n_singletons", "n_mondres_size_gt_10", "largest_mondre_size", "classification"]
    ].to_dict(orient="records")
    grid_table = results[results["distance_type"] == "grid_normalized"][
        ["n_alpha", "n_alpha_G", "delta", "n_admissible_models", "n_edges", "n_mondres", "n_singletons", "n_mondres_size_gt_10", "largest_mondre_size", "classification"]
    ].to_dict(orient="records")

    return {
        "project": "Unite 137",
        "version": "v0.2",
        "analysis": "grid robustness test",
        "scientific_warning": "Toy-model components are numerical graph components, not physical universes.",
        "reference_case": {
            "score": REFERENCE_SCORE,
            "distance": "theta_log",
            "epsilon_min": REFERENCE_EPSILON_MIN,
            "epsilon": REFERENCE_EPSILON,
            "delta": REFERENCE_DELTA,
            "previous_stress_test_mondres_at_101x121": 46,
            "robustness_recomputed_mondres_at_101x121": int(reference["n_mondres"]),
            "robustness_recomputed_largest_at_101x121": int(reference["largest_mondre_size"]),
            "diagnosis": (
                "The previous 46-component result is not reproduced when grid-neighbor "
                "offsets are computed from the exact grid spacing; this suggests a "
                "threshold/discretization artifact near delta=0.05."
            ),
        },
        "grid_resolutions": [{"n_alpha": a, "n_alpha_G": g, "n_models": a * g} for a, g in GRID_RESOLUTIONS],
        "theta_deltas": THETA_DELTAS,
        "grid_normalized_deltas": GRID_DELTAS,
        "classification_counts": {key: int(value) for key, value in counts.items()},
        "reference_101x121_theta_delta_0_05": {
            "n_admissible_models": int(reference["n_admissible_models"]),
            "n_edges": int(reference["n_edges"]),
            "n_mondres": int(reference["n_mondres"]),
            "n_singletons": int(reference["n_singletons"]),
            "n_mondres_size_gt_10": int(reference["n_mondres_size_gt_10"]),
            "largest_mondre_size": int(reference["largest_mondre_size"]),
            "classification": str(reference["classification"]),
        },
        "same_delta_201x241_theta_delta_0_05": {
            "n_admissible_models": int(high_res_reference["n_admissible_models"]),
            "n_edges": int(high_res_reference["n_edges"]),
            "n_mondres": int(high_res_reference["n_mondres"]),
            "n_singletons": int(high_res_reference["n_singletons"]),
            "n_mondres_size_gt_10": int(high_res_reference["n_mondres_size_gt_10"]),
            "largest_mondre_size": int(high_res_reference["largest_mondre_size"]),
            "classification": str(high_res_reference["classification"]),
        },
        "theta_log_results": theta_table,
        "grid_normalized_results": grid_table,
        "outputs": {
            "results_csv": "outputs_v0_2/grid_robustness_results.csv",
            "summary_json": "outputs_v0_2/grid_robustness_summary.json",
            "components_plot": "outputs_v0_2/grid_robustness_components_by_resolution.png",
            "largest_component_plot": "outputs_v0_2/grid_robustness_largest_component_by_resolution.png",
            "singletons_plot": "outputs_v0_2/grid_robustness_singletons_by_resolution.png",
            "example_51x61": "outputs_v0_2/grid_robustness_example_51x61.png",
            "example_101x121": "outputs_v0_2/grid_robustness_example_101x121.png",
            "example_201x241": "outputs_v0_2/grid_robustness_example_201x241.png",
        },
    }


def main() -> None:
    OUTPUT_DIR.mkdir(exist_ok=True)
    results, examples = run_grid_tests()
    results.to_csv(OUTPUT_DIR / "grid_robustness_results.csv", index=False)

    save_line_plot(results, "n_mondres", "grid_robustness_components_by_resolution.png", "nombre de Mondres")
    save_line_plot(results, "largest_mondre_size", "grid_robustness_largest_component_by_resolution.png", "taille du plus grand Mondre")
    save_line_plot(results, "n_singletons", "grid_robustness_singletons_by_resolution.png", "nombre de singletons")

    for n_alpha, n_alpha_g, output_name in [
        (51, 61, "grid_robustness_example_51x61.png"),
        (101, 121, "grid_robustness_example_101x121.png"),
        (201, 241, "grid_robustness_example_201x241.png"),
    ]:
        labeled = examples[(n_alpha, n_alpha_g, "theta_log", REFERENCE_DELTA)]
        save_example_plot(
            labeled,
            output_name,
            f"theta_log, delta={REFERENCE_DELTA}, grid={n_alpha}x{n_alpha_g}",
        )

    summary = build_summary(results)
    with (OUTPUT_DIR / "grid_robustness_summary.json").open("w", encoding="utf-8") as handle:
        json.dump(summary, handle, indent=2)
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
