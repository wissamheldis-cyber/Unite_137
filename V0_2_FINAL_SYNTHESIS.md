# V0.2 FINAL SYNTHESIS — Unite 137

Date : 2026-06-24

## 1. Perimetre de la v0.2

La v0.2 d'Unite 137 est volontairement limitee a un modele-jouet a deux parametres :

```latex
\theta=(\alpha,\alpha_G).
```

Avec :

- \(\alpha\), constante de structure fine ;
- \(\alpha_G=Gm_p^2/(\hbar c)\), couplage gravitationnel sans dimension a l'echelle du proton.

La v0.2 ne developpe pas \(\Lambda\), \(Q\), \(\eta\), Atom, Davenport, ni les passages physiques entre Mondres.

Les resultats ne sont pas presentes comme des preuves d'univers paralleles. Les Mondres sont seulement des composantes connexes dans un graphe de modele-jouet.

## 2. Modele-jouet

La grille utilise des coordonnees logarithmiques :

```latex
x=\log_{10}(\alpha/\alpha_0)
```

```latex
y=\log_{10}(\alpha_G/\alpha_{G,0})
```

Trois indicateurs-jouets normalises sont calcules :

- \(I_a\), indicateur atomique simplifie ;
- \(I_s\), indicateur stellaire simplifie ;
- \(I_p\), indicateur d'equilibre simplifie.

Le score baseline est :

```latex
\kappa=\frac{I_a+I_s+I_p}{3}.
```

Un modele est admissible si :

```latex
\kappa\ge\varepsilon.
```

Deux modeles admissibles sont relies si leur distance est inferieure ou egale a \(\delta\). Les Mondres sont les composantes connexes du graphe obtenu.

## 3. Run baseline

Script :

```text
notebooks_v0_2/01_modele_jouet_alpha_alpha_G.py
```

Parametres :

| Parametre | Valeur |
|---|---:|
| \(n_\alpha\) | 101 |
| \(n_{\alpha_G}\) | 121 |
| modeles totaux | 12 221 |
| \(A\) | 1.0 |
| \(G\) | 3.0 |
| \(B\) | 1.5 |
| \(\varepsilon\) | 0.60 |
| \(\delta\) | 0.10 |

Resultats :

| Grandeur | Valeur |
|---|---:|
| modeles admissibles | 3 655 |
| aretes | 1 595 558 |
| Mondres | 1 |
| taille du plus grand Mondre | 3 655 |

Interpretation prudente : avec les indicateurs et seuils actuels, la region admissible est connectee.

## 4. Analyse de sensibilite

Script :

```text
notebooks_v0_2/02_sensitivity_analysis.py
```

Seuils testes :

```latex
\varepsilon\in\{0.50,0.60,0.70,0.80,0.90\}
```

```latex
\delta\in\{0.02,0.05,0.08,0.10,0.15,0.20\}
```

Resultat :

```text
30 combinaisons testees, 30 cas a 1 seul Mondre.
```

Conclusion : le modele naturel v0.2 reste connecte dans la distance observable actuelle. Cela vient de la continuite des indicateurs et de l'absence de trous ou de zones d'exclusion internes.

## 5. Stress test topologique

Script :

```text
notebooks_v0_2/03_topology_stress_test.py
```

Le stress test a compare :

- moyenne arithmetique ;
- moyenne geometrique ;
- score minimum ;
- admissibilite avec \(\varepsilon_{\min}\) ;
- distance observable ;
- distance parametrique `theta_log` ;
- distance hybride.

Resultat brut :

| Grandeur | Valeur |
|---|---:|
| combinaisons testees | 1 296 |
| cas a un seul composant | 820 |
| cas fragmentes | 476 |
| cas fragmentes avec plus d'un Mondre de taille > 10 | 104 |

Le stress test a trouve un cas apparemment interessant :

| Score | Distance | \(\varepsilon_{\min}\) | \(\varepsilon\) | \(\delta\) | Grille | Mondres |
|---|---|---:|---:|---:|---|---:|
| moyenne arithmetique | `theta_log` | 0.0 | 0.50 | 0.05 | 101x121 | 46 |

Ce resultat a ete conserve comme observation numerique, mais il devait etre verifie par robustesse de grille.

## 6. Test de robustesse de grille

Script :

```text
notebooks_v0_2/04_grid_robustness_test.py
```

Le test a repris le cas des 46 Mondres et l'a teste a plusieurs resolutions :

- 51x61 ;
- 101x121 ;
- 151x181 ;
- 201x241.

Il a aussi compare :

- `theta_log`, distance absolue dans le plan \((x,y)\) ;
- `grid_normalized`, distance exprimee en nombre de pas de grille.

Resultat cle :

| Grille | Distance | \(\delta\) | Mondres |
|---|---|---:|---:|
| 101x121 | `theta_log` | 0.05 | 1 |
| 201x241 | `theta_log` | 0.05 | 1 |
| toutes resolutions | `grid_normalized` | 1.01, 1.5, 2.0, 3.0 | 1 |

Le cas des 46 Mondres n'est donc pas robuste. Il est reclasse comme fragmentation numerique non robuste, probablement liee au seuil \(\delta\), au pas de grille et au traitement flottant des distances.

## 7. Conclusion finale v0.2

La conclusion finale de la v0.2 est :

> Le modele-jouet \((\alpha,\alpha_G)\) actuel produit essentiellement une region admissible connectee. Les fragmentations multiples observees dans certains stress tests ne sont pas robustes et semblent principalement liees a la discretisation, au choix de distance et au placement du seuil \(\delta\) par rapport au pas de grille.

La v0.2 a donc reussi son objectif principal : construire une chaine calculable et testable. Elle n'a pas encore produit de Mondres multiples robustes.

## 8. Ce que la v0.2 signifie

La v0.2 montre que :

- le pipeline parametres -> indicateurs -> score -> graphe -> composantes fonctionne ;
- les sorties CSV, JSON et PNG sont reproductibles ;
- la distance observable baseline surconnecte la region admissible ;
- la distance parametrique peut fragmenter, mais souvent par effet de grille ;
- la robustesse doit devenir un critere central avant de parler de Mondres multiples.

## 9. Ce que la v0.2 ne signifie pas

La v0.2 ne montre pas :

- que les Mondres existent physiquement ;
- qu'il existe des univers paralleles reels ;
- que les indicateurs-jouets sont des lois physiques ;
- qu'il existe des passages entre Mondres ;
- qu'une fragmentation numerique suffit a produire une conclusion scientifique.

## 10. Implication directe

La v0.3 doit abandonner l'espoir de faire emerger des Mondres robustes a partir d'indicateurs trop lisses. Elle doit introduire des contraintes plus structurees dans le plan \((\alpha,\alpha_G)\), inspirees de la litterature physique, notamment Adams 2008/2015.

