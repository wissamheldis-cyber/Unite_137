# Preuve : pourquoi les Mondres forment une partition

## Niveau simple

Si on relie les univers par des petites étapes, alors on peut créer des groupes. Chaque univers appartient à un groupe. Deux groupes ne se chevauchent pas. Donc les Mondres forment une partition.

## Version formelle

On travaille dans :

```latex
\Omega_\kappa^\varepsilon
```

On suppose que \(\Delta_\Omega\) est symétrique et non négative.

On définit :

```latex
\omega_i\sim_{\delta,\varepsilon}\omega_j
```

s’il existe une chaîne finie :

```latex
\omega_i=\omega_0,\omega_1,\ldots,\omega_n=\omega_j
```

avec :

```latex
\Delta_\Omega(\omega_l,\omega_{l+1})\le\delta
```

pour chaque étape.

## Réflexivité

Tout univers est relié à lui-même par une chaîne de longueur 0.

Donc :

```latex
\omega\sim_{\delta,\varepsilon}\omega
```

## Symétrie

Si \(\omega_i\) est relié à \(\omega_j\) par une chaîne, alors on peut lire la chaîne à l’envers. Comme la distance est symétrique, chaque étape reste valide.

Donc :

```latex
\omega_i\sim_{\delta,\varepsilon}\omega_j
\Rightarrow
\omega_j\sim_{\delta,\varepsilon}\omega_i
```

## Transitivité

Si \(\omega_i\) est relié à \(\omega_j\), et \(\omega_j\) est relié à \(\omega_k\), on colle les deux chaînes.

Donc :

```latex
\omega_i\sim_{\delta,\varepsilon}\omega_j
\land
\omega_j\sim_{\delta,\varepsilon}\omega_k
\Rightarrow
\omega_i\sim_{\delta,\varepsilon}\omega_k
```

## Conclusion

La relation est une relation d’équivalence. Les Mondres sont donc les classes d’équivalence de cette relation.

```latex
\Omega_\kappa^\varepsilon=\bigsqcup_k\mathfrak M_k^{\delta,\varepsilon}
```

Cette équation signifie : l’espace cohérent est découpé en Mondres disjoints.
