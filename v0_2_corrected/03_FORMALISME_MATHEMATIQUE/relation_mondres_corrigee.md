# Relation d'equivalence corrigee

## Probleme corrige depuis la v0.1

La v0.1 disait que la relation par chaines est une relation d'equivalence si \(\Delta_\Omega\) est symetrique et non negative.

La formulation correcte est plus precise :

- la reflexivite vient du fait qu'on autorise les chaines de longueur 0 ;
- la symetrie vient de la symetrie de la relation elementaire ;
- la transitivite vient du collage des chaines.

La non-negativite de \(\Delta_\Omega\) est naturelle pour une distance, mais elle n'est pas l'argument central de la preuve d'equivalence.

## Relation elementaire

On travaille dans l'ensemble admissible :

```latex
\Omega_\kappa^\varepsilon.
```

Pour \(\delta\ge0\), on definit :

```latex
R_\delta(\omega,\omega')
\Longleftrightarrow
\Delta_\Omega(\omega,\omega')\le\delta.
```

Si \(\Delta_\Omega\) est symetrique, alors \(R_\delta\) est symetrique.

## Relation par chaines

On dit que :

```latex
\omega_i\sim_{\delta,\varepsilon}\omega_j
```

s'il existe une chaine :

```latex
\omega_i=\omega_0,\omega_1,\ldots,\omega_n=\omega_j
```

avec \(n\ge0\), tous les \(\omega_l\) admissibles, et :

```latex
R_\delta(\omega_l,\omega_{l+1})
```

pour chaque etape.

## Pourquoi c'est une relation d'equivalence

### Reflexivite

Un modele est relie a lui-meme par une chaine de longueur 0.

### Symetrie

Si une chaine va de \(\omega_i\) a \(\omega_j\), on peut la lire a l'envers. Cela marche parce que \(R_\delta\) est symetrique.

### Transitivite

Si une chaine va de \(\omega_i\) a \(\omega_j\), et une autre de \(\omega_j\) a \(\omega_k\), on colle les deux chaines.

## Consequence

Les Mondres forment une partition de l'espace admissible :

```latex
\Omega_\kappa^\varepsilon
=
\bigsqcup_k \mathfrak M_k^{\delta,\varepsilon}.
```

Cela signifie que chaque modele admissible appartient a un Mondre et a un seul.

