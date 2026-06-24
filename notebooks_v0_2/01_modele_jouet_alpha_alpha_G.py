"""Unite 137 v0.2 -- modele-jouet (alpha, alpha_G).

This script generates a logarithmic parameter grid around the observed
reference values of alpha and alpha_G, computes toy normalized indicators,
filters admissible models, builds a neighbor graph, extracts connected
components ("Mondres"), and writes CSV/JSON/PNG outputs.

Scientific caution:
- The indicators below are toy indicators, not physical laws.
- The resulting Mondres are graph components inside this toy model, not proof
  of parallel universes or physical passages.
"""

from __future__ import annotations

import json
import math
import os
from dataclasses import dataclass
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

try:
    import networkx as nx

    NETWORKX_AVAILABLE = True
except ImportError:
    nx = None
    NETWORKX_AVAILABLE = False


# Reference values used by the toy model.
# alpha inverse: CODATA 2022 recommended value, rounded here to the digits used
# by the v0.2 dossier.
ALPHA_INV_0 = 137.035999177
ALPHA_0 = 1.0 / ALPHA_INV_0

# Dimensionless gravitational coupling between two protons.
# Adams 2015 gives alpha_G approximately 5.91e-39 for our universe.
ALPHA_G_0 = 5.91e-39

# Grid settings in decimal logarithmic coordinates:
# x = log10(alpha / alpha0), y = log10(alpha_G / alphaG0).
ALPHA_DECADES = (-1.0, 1.0)
ALPHA_G_DECADES = (-3.0, 3.0)
N_ALPHA = 101
N_ALPHA_G = 121

# Toy indicator widths from v0.2.
A_WIDTH = 1.0
G_WIDTH = 3.0
B_WIDTH = 1.5

# Thresholds.
EPSILON = 0.60
DELTA = 0.10


def clip01(values: np.ndarray | float) -> np.ndarray | float:
    """Clip values to the closed interval [0, 1]."""
    return np.clip(values, 0.0, 1.0)


def generate_grid() -> pd.DataFrame:
    """Generate the logarithmic grid of model parameters."""
    x_values = np.linspace(ALPHA_DECADES[0], ALPHA_DECADES[1], N_ALPHA)
    y_values = np.linspace(ALPHA_G_DECADES[0], ALPHA_G_DECADES[1], N_ALPHA_G)
    xx, yy = np.meshgrid(x_values, y_values, indexing="xy")

    alpha = ALPHA_0 * np.power(10.0, xx.ravel())
    alpha_g = ALPHA_G_0 * np.power(10.0, yy.ravel())

    df = pd.DataFrame(
        {
            "model_id": np.arange(xx.size, dtype=int),
            "alpha": alpha,
            "alpha_G": alpha_g,
            "x": xx.ravel(),
            "y": yy.ravel(),
        }
    )
    return df


def compute_indicators(df: pd.DataFrame) -> pd.DataFrame:
    """Compute toy indicators and kappa score."""
    x = df["x"].to_numpy()
    y = df["y"].to_numpy()

    i_a = clip01(1.0 - np.abs(x) / A_WIDTH)
    i_s = clip01(1.0 - np.abs(y) / G_WIDTH)
    radius = np.sqrt((x / A_WIDTH) ** 2 + (y / G_WIDTH) ** 2)
    i_p = clip01(1.0 - radius / B_WIDTH)
    kappa = (i_a + i_s + i_p) / 3.0

    out = df.copy()
    out["I_a"] = i_a
    out["I_s"] = i_s
    out["I_p"] = i_p
    out["kappa"] = kappa
    out["admissible"] = out["kappa"] >= EPSILON
    return out


def observable_distance_matrix_chunk(obs_i: np.ndarray, obs_j: np.ndarray) -> np.ndarray:
    """Mean L1 distance in observable space for one-to-many comparisons."""
    return np.mean(np.abs(obs_j - obs_i), axis=1)


class UnionFind:
    """Small union-find implementation for connected components."""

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

    def components(self) -> list[list[int]]:
        groups: dict[int, list[int]] = {}
        for node in self.parent:
            groups.setdefault(self.find(node), []).append(node)
        return list(groups.values())


def connected_components_fallback(admissible: pd.DataFrame) -> tuple[list[list[int]], int]:
    """Build threshold graph implicitly and return components using union-find."""
    ids = admissible["model_id"].to_numpy(dtype=int)
    obs = admissible[["I_a", "I_s", "I_p"]].to_numpy(dtype=float)
    uf = UnionFind(ids)
    edge_count = 0

    for local_i, model_id in enumerate(ids):
        if local_i + 1 >= len(ids):
            continue
        distances = observable_distance_matrix_chunk(obs[local_i], obs[local_i + 1 :])
        neighbor_offsets = np.flatnonzero(distances <= DELTA)
        edge_count += int(len(neighbor_offsets))
        for offset in neighbor_offsets:
            uf.union(int(model_id), int(ids[local_i + 1 + offset]))

    return uf.components(), edge_count


def connected_components_networkx(admissible: pd.DataFrame) -> tuple[list[list[int]], int]:
    """Build threshold graph with NetworkX if it is available."""
    ids = admissible["model_id"].to_numpy(dtype=int)
    obs = admissible[["I_a", "I_s", "I_p"]].to_numpy(dtype=float)

    graph = nx.Graph()
    graph.add_nodes_from(int(model_id) for model_id in ids)
    edge_count = 0

    for local_i, model_id in enumerate(ids):
        if local_i + 1 >= len(ids):
            continue
        distances = observable_distance_matrix_chunk(obs[local_i], obs[local_i + 1 :])
        neighbor_offsets = np.flatnonzero(distances <= DELTA)
        edges = [(int(model_id), int(ids[local_i + 1 + offset])) for offset in neighbor_offsets]
        graph.add_edges_from(edges)
        edge_count += len(edges)

    return [list(component) for component in nx.connected_components(graph)], edge_count


def assign_mondres(models: pd.DataFrame, components: list[list[int]]) -> pd.DataFrame:
    """Assign a mondre_id to each admissible model."""
    ordered_components = sorted(components, key=lambda comp: (-len(comp), min(comp)))
    mondre_map: dict[int, int] = {}
    for mondre_id, component in enumerate(ordered_components, start=1):
        for model_id in component:
            mondre_map[int(model_id)] = mondre_id

    out = models.copy()
    out["mondre_id"] = out["model_id"].map(mondre_map)
    return out


def summarize_mondres(admissible: pd.DataFrame) -> pd.DataFrame:
    """Create one row per Mondre."""
    grouped = admissible.groupby("mondre_id", dropna=True)
    summary = grouped.agg(
        size=("model_id", "count"),
        x_min=("x", "min"),
        x_max=("x", "max"),
        y_min=("y", "min"),
        y_max=("y", "max"),
        kappa_min=("kappa", "min"),
        kappa_mean=("kappa", "mean"),
        kappa_max=("kappa", "max"),
        I_a_mean=("I_a", "mean"),
        I_s_mean=("I_s", "mean"),
        I_p_mean=("I_p", "mean"),
    )
    return summary.reset_index().sort_values(["size", "mondre_id"], ascending=[False, True])


def save_plots(models: pd.DataFrame, admissible: pd.DataFrame, mondres: pd.DataFrame) -> None:
    """Save requested PNG maps."""
    plt.figure(figsize=(9, 7))
    plt.scatter(models["x"], models["y"], s=6, c="#d0d0d0", linewidths=0, label="Tous les modeles")
    scatter = plt.scatter(
        admissible["x"],
        admissible["y"],
        s=10,
        c=admissible["kappa"],
        cmap="viridis",
        linewidths=0,
        label="Modeles admissibles",
    )
    plt.colorbar(scatter, label="kappa")
    plt.axvline(0, color="black", linewidth=0.8, alpha=0.4)
    plt.axhline(0, color="black", linewidth=0.8, alpha=0.4)
    plt.xlabel("x = log10(alpha / alpha0)")
    plt.ylabel("y = log10(alpha_G / alphaG0)")
    plt.title("Unite 137 v0.2 -- modeles admissibles")
    plt.legend(loc="upper right")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "map_admissible_models.png", dpi=180)
    plt.close()

    plt.figure(figsize=(9, 7))
    if len(admissible) > 0 and admissible["mondre_id"].notna().any():
        color_values = admissible["mondre_id"].astype(int)
        scatter = plt.scatter(
            admissible["x"],
            admissible["y"],
            s=10,
            c=color_values,
            cmap="tab20",
            linewidths=0,
        )
        plt.colorbar(scatter, label="mondre_id")
    else:
        plt.scatter([], [])
    plt.axvline(0, color="black", linewidth=0.8, alpha=0.4)
    plt.axhline(0, color="black", linewidth=0.8, alpha=0.4)
    plt.xlabel("x = log10(alpha / alpha0)")
    plt.ylabel("y = log10(alpha_G / alphaG0)")
    plt.title("Unite 137 v0.2 -- Mondres du modele-jouet")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "map_mondres.png", dpi=180)
    plt.close()


def main() -> None:
    OUTPUT_DIR.mkdir(exist_ok=True)

    models = compute_indicators(generate_grid())
    admissible = models[models["admissible"]].copy()

    if len(admissible) == 0:
        components: list[list[int]] = []
        edge_count = 0
    elif NETWORKX_AVAILABLE:
        components, edge_count = connected_components_networkx(admissible)
    else:
        components, edge_count = connected_components_fallback(admissible)

    models_with_mondres = assign_mondres(models, components)
    admissible_with_mondres = models_with_mondres[models_with_mondres["admissible"]].copy()
    mondres = summarize_mondres(admissible_with_mondres) if len(admissible_with_mondres) else pd.DataFrame()

    models_with_mondres.to_csv(OUTPUT_DIR / "models.csv", index=False)
    admissible_with_mondres.to_csv(OUTPUT_DIR / "admissible_models.csv", index=False)
    mondres.to_csv(OUTPUT_DIR / "mondres.csv", index=False)
    save_plots(models_with_mondres, admissible_with_mondres, mondres)

    largest_mondre_size = int(mondres["size"].max()) if len(mondres) else 0
    summary = {
        "project": "Unite 137",
        "version": "v0.2",
        "model_scope": "toy model with theta=(alpha, alpha_G)",
        "scientific_warning": (
            "Toy indicators are not physical laws; Mondres are connected components "
            "inside this simplified model, not proof of parallel universes."
        ),
        "alpha_inv_0": ALPHA_INV_0,
        "alpha_0": ALPHA_0,
        "alpha_G_0": ALPHA_G_0,
        "alpha_decades": list(ALPHA_DECADES),
        "alpha_G_decades": list(ALPHA_G_DECADES),
        "n_alpha": N_ALPHA,
        "n_alpha_G": N_ALPHA_G,
        "A": A_WIDTH,
        "G": G_WIDTH,
        "B": B_WIDTH,
        "epsilon": EPSILON,
        "delta": DELTA,
        "n_models": int(len(models_with_mondres)),
        "n_admissible_models": int(len(admissible_with_mondres)),
        "n_edges_threshold_graph": int(edge_count),
        "n_mondres": int(len(mondres)),
        "largest_mondre_size": largest_mondre_size,
        "networkx_available": NETWORKX_AVAILABLE,
        "outputs": {
            "models_csv": "outputs_v0_2/models.csv",
            "admissible_models_csv": "outputs_v0_2/admissible_models.csv",
            "mondres_csv": "outputs_v0_2/mondres.csv",
            "summary_json": "outputs_v0_2/summary.json",
            "map_admissible_models_png": "outputs_v0_2/map_admissible_models.png",
            "map_mondres_png": "outputs_v0_2/map_mondres.png",
        },
    }
    with (OUTPUT_DIR / "summary.json").open("w", encoding="utf-8") as handle:
        json.dump(summary, handle, indent=2)

    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
