# Architecture technique — Unité 137

## Pipeline général

```text
1. Définir l'espace des constantes Θ
2. Générer des points θ_i
3. Construire les univers-paramètres ω_i
4. Calculer les observables F(ω_i)
5. Calculer le score κ(ω_i)
6. Filtrer Ωκ
7. Calculer les distances ΔΩ
8. Détecter les clusters/Mondres
9. Visualiser l'atlas
10. Documenter les limites
```

## Modules

### `constants/`

Définit les constantes, bornes, échelles, unités, transformations logarithmiques.

### `simulation/`

Calcule les observables.

### `coherence/`

Construit le score \(\kappa\).

### `distance/`

Construit \(\Delta_\Omega\).

### `clustering/`

Détecte les Mondres.

### `visualization/`

Produit les cartes 2D/3D.

### `docs/`

Explique tout, source tout, garde la traçabilité.
