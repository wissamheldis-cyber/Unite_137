# TECHNICAL_REPORT v0.2

Date : 2026-06-24

Script execute :

```text
notebooks_v0_2/01_modele_jouet_alpha_alpha_G.py
```

## 1. Perimetre

Le calcul porte uniquement sur le modele-jouet v0.2 :

```latex
\theta=(\alpha,\alpha_G).
```

Le script ne developpe pas \(\Lambda\), \(Q\), \(\eta\), Atom, Davenport, ni des passages physiques entre Mondres.

## 2. Parametres de reference

Valeurs utilisees par le script :

| Parametre | Valeur |
|---|---:|
| \(\alpha_0^{-1}\) | 137.035999177 |
| \(\alpha_0\) | 0.0072973525643314245 |
| \(\alpha_{G,0}\) | \(5.91\times10^{-39}\) |

Coordonnees logarithmiques :

```latex
x=\log_{10}(\alpha/\alpha_0)
```

```latex
y=\log_{10}(\alpha_G/\alpha_{G,0})
```

## 3. Grille

| Grandeur | Valeur |
|---|---:|
| intervalle \(x\) | \([-1,1]\) |
| intervalle \(y\) | \([-3,3]\) |
| nombre de valeurs de \(\alpha\) | 101 |
| nombre de valeurs de \(\alpha_G\) | 121 |
| nombre total de modeles | 12 221 |

## 4. Indicateurs-jouets

Largeurs utilisees :

| Parametre | Valeur |
|---|---:|
| \(A\) | 1.0 |
| \(G\) | 3.0 |
| \(B\) | 1.5 |

Les indicateurs sont :

```latex
I_a(\theta)
=
\operatorname{clip}_{[0,1]}
\left(1-\frac{|x|}{A}\right)
```

```latex
I_s(\theta)
=
\operatorname{clip}_{[0,1]}
\left(1-\frac{|y|}{G}\right)
```

```latex
I_p(\theta)
=
\operatorname{clip}_{[0,1]}
\left(1-\frac{\sqrt{(x/A)^2+(y/G)^2}}{B}\right)
```

Attention : ces indicateurs sont des indicateurs-jouets. Ils ne sont pas des lois physiques.

## 5. Coherence et seuils

Score :

```latex
\kappa=\frac{I_a+I_s+I_p}{3}
```

Seuils :

| Seuil | Valeur | Role |
|---|---:|---|
| \(\varepsilon\) | 0.60 | garder les modeles admissibles |
| \(\delta\) | 0.10 | relier deux modeles admissibles proches |

Distance :

```latex
\Delta_\Omega(\omega_i,\omega_j)
=
\frac{|I_a^i-I_a^j|+|I_s^i-I_s^j|+|I_p^i-I_p^j|}{3}
```

## 6. Resultats

| Resultat | Valeur |
|---|---:|
| modeles generes | 12 221 |
| modeles admissibles | 3 655 |
| aretes du graphe de voisinage | 1 595 558 |
| Mondres trouves | 1 |
| taille du plus grand Mondre | 3 655 |
| NetworkX disponible | non |

Le script a utilise l'implementation interne par union-find/BFS logique, car `networkx` n'etait pas disponible.

## 7. Mondre trouve

Le fichier `outputs_v0_2/mondres.csv` contient un seul Mondre :

| mondre_id | taille | \(x_{min}\) | \(x_{max}\) | \(y_{min}\) | \(y_{max}\) | \(\kappa_{moyen}\) |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 3 655 | -0.72 | 0.72 | -2.15 | 2.15 | 0.7333389848 |

## 8. Interpretation prudente

Avec les parametres actuels, les modeles admissibles forment une seule composante connexe. Cela signifie que, dans ce modele-jouet et avec \(\varepsilon=0.60\), \(\delta=0.10\), les points admissibles sont relies de proche en proche dans l'espace des trois indicateurs.

Ce resultat suggere seulement que le choix actuel des indicateurs et des seuils produit une region admissible connectee.

## 9. Ce que les resultats ne signifient pas

Ces resultats ne prouvent pas :

- l'existence d'univers paralleles ;
- l'existence physique des Mondres ;
- la validite physique des indicateurs \(I_a\), \(I_s\), \(I_p\) ;
- un mecanisme de passage entre modeles ;
- une theorie du tout ;
- une conclusion sur la vie reelle ou l'habitabilite reelle.

## 10. Fichiers produits

- `outputs_v0_2/models.csv`
- `outputs_v0_2/admissible_models.csv`
- `outputs_v0_2/mondres.csv`
- `outputs_v0_2/summary.json`
- `outputs_v0_2/map_admissible_models.png`
- `outputs_v0_2/map_mondres.png`

