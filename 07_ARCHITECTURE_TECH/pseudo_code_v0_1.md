# Pseudo-code v0.1

```python
# 1. Generate parameters
params = sample_log_grid(alpha_range, alpha_G_range, n_alpha, n_alpha_G)

# 2. For each parameter point, build a universe candidate
universes = [Universe(theta=p) for p in params]

# 3. Compute observables
for u in universes:
    u.observables = F(u.theta)

# 4. Compute coherence score
for u in universes:
    u.kappa = coherence_score(u.observables)

# 5. Keep admissible universes
Omega_kappa = [u for u in universes if u.kappa >= epsilon]

# 6. Build distance graph
G = Graph()
for u_i, u_j in pairs(Omega_kappa):
    if Delta(u_i, u_j) <= delta:
        G.add_edge(u_i, u_j)

# 7. Connected components = Mondres
mondres = connected_components(G)

# 8. Visualize
plot_parameter_space(universes, mondres)
```

## Explication simple

On crée beaucoup de mondes. On garde ceux qui tiennent debout. On relie ceux qui se ressemblent. Les groupes obtenus sont les Mondres.
