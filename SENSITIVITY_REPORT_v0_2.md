# SENSITIVITY_REPORT v0.2

Date : 2026-06-24

Script execute :

```text
notebooks_v0_2/02_sensitivity_analysis.py
```

Sorties :

- `outputs_v0_2/sensitivity_results.csv`
- `outputs_v0_2/sensitivity_summary.json`
- `outputs_v0_2/sensitivity_heatmap_mondres.png`

## 1. Perimetre

Cette analyse reste strictement dans le modele-jouet v0.2 :

```latex
\theta=(\alpha,\alpha_G).
```

Elle ne developpe pas \(\Lambda\), \(Q\), \(\eta\), Atom, Davenport, ni les passages physiques.

Les resultats ne prouvent pas l'existence d'univers paralleles. Les indicateurs \(I_a\), \(I_s\), \(I_p\) restent des indicateurs-jouets, pas des lois physiques.

## 2. Parametres testes

Valeurs testees :

```latex
\varepsilon \in \{0.50,0.60,0.70,0.80,0.90\}
```

```latex
\delta \in \{0.02,0.05,0.08,0.10,0.15,0.20\}
```

La grille reste identique au premier run :

| Parametre | Valeur |
|---|---:|
| \(n_\alpha\) | 101 |
| \(n_{\alpha_G}\) | 121 |
| modeles totaux | 12 221 |
| \(A\) | 1.0 |
| \(G\) | 3.0 |
| \(B\) | 1.5 |

## 3. Resultat global

Toutes les 30 combinaisons testees donnent :

```text
nombre de Mondres = 1
```

Donc aucun reglage teste dans cette grille de sensibilite ne fragmente l'espace admissible.

## 4. Pourquoi le premier run donne 1 seul Mondre

Le premier run utilisait :

```latex
\varepsilon=0.60,\qquad \delta=0.10.
```

Il donnait :

| Grandeur | Valeur |
|---|---:|
| modeles admissibles | 3 655 |
| aretes | 1 595 558 |
| Mondres | 1 |
| taille du plus grand Mondre | 3 655 |

La raison principale est structurelle : les indicateurs-jouets actuels sont continus et diminuent progressivement autour du point central \((x,y)=(0,0)\). Le seuil \(\varepsilon\) selectionne donc une region admissible compacte et sans trou apparent. Comme la grille est dense, les points admissibles restent relies de proche en proche dans l'espace des indicateurs.

En clair : le modele actuel fabrique une region admissible unique plutot qu'un archipel.

## 5. Quels reglages fragmentent l'espace ?

Dans les valeurs testees, aucun reglage ne fragmente l'espace.

Meme le cas le plus exigeant en distance teste :

```latex
\delta=0.02
```

reste connecte pour tous les seuils \(\varepsilon\).

Exemple :

| \(\varepsilon\) | \(\delta\) | modeles admissibles | aretes | Mondres |
|---:|---:|---:|---:|---:|
| 0.50 | 0.02 | 5 706 | 141 268 | 1 |
| 0.60 | 0.02 | 3 655 | 89 113 | 1 |
| 0.70 | 0.02 | 2 053 | 48 864 | 1 |
| 0.80 | 0.02 | 910 | 20 542 | 1 |
| 0.90 | 0.02 | 231 | 4 429 | 1 |

Cela signifie que pour obtenir plusieurs Mondres avec ce type de methode, il faudra probablement introduire au moins un des elements suivants :

- un \(\delta\) encore plus petit ;
- une grille moins dense ;
- des indicateurs avec des zones interdites ou des seuils physiques plus abrupts ;
- une distance differente ;
- une definition de \(F(\theta)\) moins radialement lisse.

## 6. Quels reglages sont trop permissifs ?

Les reglages avec grand \(\delta\), surtout :

```latex
\delta \in \{0.15,0.20\}
```

sont tres permissifs. Ils produisent beaucoup d'aretes, donc ils renforcent fortement la connectivite.

Par exemple, pour \(\varepsilon=0.50\) :

| \(\delta\) | aretes | Mondres |
|---:|---:|---:|
| 0.10 | 2 685 787 | 1 |
| 0.15 | 5 174 935 | 1 |
| 0.20 | 7 835 499 | 1 |

Ces valeurs de \(\delta\) sont utiles pour verifier que le graphe reste connecte, mais elles ne sont pas interessantes si l'objectif est de chercher une fragmentation fine.

## 7. Quels reglages sont trop stricts ?

Dans cette experience, aucun reglage teste n'est trop strict au point de produire trop peu de modeles admissibles ou une fragmentation artificielle.

Le seuil le plus strict teste :

```latex
\varepsilon=0.90
```

garde encore 231 modeles admissibles. Meme avec :

```latex
\delta=0.02
```

ces 231 modeles forment une seule composante.

Donc, pour ce modele-jouet, \(\varepsilon=0.90\) n'est pas encore "trop strict" au sens numerique. Il reduit fortement la region, mais ne la casse pas.

## 8. Reglages interessants pour v0.3

Les reglages interessants ne sont pas ceux qui donnent plusieurs Mondres, puisqu'aucun n'en donne ici. Les reglages interessants pour v0.3 sont ceux qui stressent le modele sans l'effondrer :

| Usage | Reglage propose |
|---|---|
| baseline comparable au premier run | \(\varepsilon=0.60,\delta=0.10\) |
| test de connectivite fine | \(\varepsilon=0.60,\delta=0.02\) |
| region admissible plus selective | \(\varepsilon=0.80,\delta=0.02\) |
| noyau tres strict | \(\varepsilon=0.90,\delta=0.02\) |

Pour produire vraiment plusieurs composantes en v0.3, il faudra probablement modifier la structure des indicateurs ou tester des seuils \(\delta<0.02\).

## 9. Ce que ces resultats signifient

Ces resultats montrent que, dans le modele-jouet actuel :

- la region admissible reste connectee pour les seuils testes ;
- la grille est assez dense pour maintenir des chemins de voisinage ;
- les indicateurs actuels creent un paysage lisse, centre autour de la valeur de reference ;
- le mot "Mondres" designe ici une seule composante connexe pour tous les reglages testes.

## 10. Ce que ces resultats ne signifient pas

Ces resultats ne montrent pas :

- qu'il existe un seul Mondre physique ;
- que les Mondres existent reellement ;
- qu'il existe des univers paralleles ;
- qu'il existe des passages physiques entre univers ;
- que les indicateurs-jouets decrivent correctement la physique atomique, stellaire ou planetaire ;
- que des modeles plus realistes ne produiraient pas plusieurs composantes.

## 11. Conclusion

L'analyse de sensibilite explique pourquoi le premier run donnait 1 seul Mondre : le modele actuel est continu, lisse et centre, et la grille relie les points admissibles de proche en proche.

La prochaine etape utile n'est pas d'interpreter ce Mondre unique comme une conclusion physique. La prochaine etape est de tester des variantes plus discriminantes du modele-jouet : \(\delta\) plus petit, indicateurs avec contraintes plus nettes, ou fonctions \(F(\theta)\) inspirees plus directement de la litterature Adams 2008/2015.

## 12. Note de consolidation finale

Les analyses suivantes confirment le diagnostic de cette sensibilite initiale : le modele naturel v0.2 reste connecte avec les definitions les plus coherentes.

Le stress test topologique a bien trouve des fragmentations numeriques pour certaines distances et certains seuils. Cependant, le test de robustesse de grille a montre que le cas le plus visible, celui des 46 Mondres avec `theta_log`, \(\varepsilon=0.50\) et \(\delta=0.05\), n'est pas robuste. Il disparait quand on controle explicitement le pas de grille.

Conclusion consolidee : dans sa forme actuelle, la v0.2 produit principalement une region admissible connectee. Les fragmentations observees sont des effets numeriques de seuil, de distance ou de discretisation, pas des structures physiques.
