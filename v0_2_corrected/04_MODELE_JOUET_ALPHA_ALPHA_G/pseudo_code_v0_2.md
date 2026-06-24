# Pseudo-code v0.2

```python
from math import log10, sqrt


def clip01(z):
    return min(1.0, max(0.0, z))


def indicators(alpha, alpha_G, alpha0, alphaG0, A=1.0, G=3.0, B=1.5):
    x = log10(alpha / alpha0)
    y = log10(alpha_G / alphaG0)

    I_a = clip01(1.0 - abs(x) / A)
    I_s = clip01(1.0 - abs(y) / G)
    I_p = clip01(1.0 - sqrt((x / A) ** 2 + (y / G) ** 2) / B)

    return (I_a, I_s, I_p)


def kappa(obs):
    return sum(obs) / len(obs)


def distance(obs_i, obs_j):
    return sum(abs(a - b) for a, b in zip(obs_i, obs_j)) / len(obs_i)


# 1. Generate a logarithmic grid of parameters.
grid = generate_log_grid(
    alpha_center=alpha0,
    alpha_G_center=alphaG0,
    alpha_decades=(-1, 1),
    alpha_G_decades=(-3, 3),
    n_alpha=100,
    n_alpha_G=100,
)

# 2. Compute indicators and coherence score.
models = []
for theta in grid:
    obs = indicators(theta.alpha, theta.alpha_G, alpha0, alphaG0)
    score = kappa(obs)
    models.append({
        "theta": theta,
        "omega": f"omega_{theta.id}",
        "F": obs,
        "kappa": score,
    })

# 3. Keep admissible models.
epsilon = 0.60
admissible = [m for m in models if m["kappa"] >= epsilon]

# 4. Build graph of close admissible models.
delta = 0.10
graph = Graph()
for m in admissible:
    graph.add_node(m["omega"])

for m_i, m_j in all_pairs(admissible):
    if distance(m_i["F"], m_j["F"]) <= delta:
        graph.add_edge(m_i["omega"], m_j["omega"])

# 5. Connected components are Mondres.
mondres = connected_components(graph)
```

## Lecture simple

1. On fabrique beaucoup de points \((\alpha,\alpha_G)\).
2. On calcule trois indicateurs pour chaque point.
3. On fait la moyenne pour obtenir \(\kappa\).
4. On garde les points au-dessus du seuil \(\varepsilon\).
5. On relie les points proches selon \(\delta\).
6. Les groupes relies sont les Mondres.

