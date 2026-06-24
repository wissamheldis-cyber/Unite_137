# GRID_ROBUSTNESS_REPORT v0.2

Date : 2026-06-24

Script execute :

```text
notebooks_v0_2/04_grid_robustness_test.py
```

Outputs :

- `outputs_v0_2/grid_robustness_results.csv`
- `outputs_v0_2/grid_robustness_summary.json`
- `outputs_v0_2/grid_robustness_components_by_resolution.png`
- `outputs_v0_2/grid_robustness_largest_component_by_resolution.png`
- `outputs_v0_2/grid_robustness_singletons_by_resolution.png`
- `outputs_v0_2/grid_robustness_example_51x61.png`
- `outputs_v0_2/grid_robustness_example_101x121.png`
- `outputs_v0_2/grid_robustness_example_201x241.png`

## 1. Cas repris du stress test

Le cas repris est celui qui semblait interessant dans le stress test topologique :

| Element | Valeur |
|---|---|
| score | `arithmetic_mean` |
| distance | `theta_log` |
| \(\varepsilon_{\min}\) | 0.0 |
| \(\varepsilon\) | 0.50 |
| \(\delta\) | 0.05 |

Dans le stress test precedent, ce cas avait produit 46 Mondres pour la grille \(101\times121\).

## 2. Pourquoi ce cas semblait interessant

Ce cas semblait interessant parce qu'il produisait plusieurs composantes non triviales :

- beaucoup plus qu'un seul Mondre ;
- pas seulement des singletons ;
- plusieurs composantes de taille superieure a 10 ;
- une distance interpretable directement dans le plan \((x,y)\), avec :

```latex
x=\log_{10}(\alpha/\alpha_0),
\qquad
y=\log_{10}(\alpha_G/\alpha_{G,0}).
```

Il etait donc un bon candidat pour verifier si la fragmentation etait robuste ou seulement numerique.

## 3. Methode de robustesse

Quatre resolutions de grille ont ete testees :

| \(n_\alpha\) | \(n_{\alpha_G}\) | modeles |
|---:|---:|---:|
| 51 | 61 | 3 111 |
| 101 | 121 | 12 221 |
| 151 | 181 | 27 331 |
| 201 | 241 | 48 441 |

Pour chaque resolution, deux familles de distance ont ete testees.

### Distance `theta_log`

```latex
d_\Theta((x_i,y_i),(x_j,y_j))
=
\sqrt{(x_i-x_j)^2+(y_i-y_j)^2}
```

avec :

```latex
\delta\in\{0.02,0.03,0.04,0.05,0.06,0.08,0.10\}.
```

### Distance `grid_normalized`

```latex
d_{\text{grid}}((x_i,y_i),(x_j,y_j))
=
\sqrt{
\left(\frac{x_i-x_j}{\Delta x}\right)^2
+
\left(\frac{y_i-y_j}{\Delta y}\right)^2
}
```

avec :

```latex
\delta_{\text{grid}}\in\{1.01,1.5,2.0,3.0\}.
```

Cette distance mesure les distances en nombre de pas de grille. Elle permet de separer une fragmentation geometrique d'un simple effet de resolution.

## 4. Changement du nombre de Mondres avec la resolution

Pour le cas de reference `theta_log`, \(\delta=0.05\), le resultat change fortement avec la resolution :

| Grille | admissibles | aretes | Mondres | singletons | plus grand Mondre | classification |
|---|---:|---:|---:|---:|---:|---|
| 51x61 | 1 431 | 1 376 | 55 | 2 | 45 | B |
| 101x121 | 5 706 | 16 703 | 1 | 0 | 5 706 | C |
| 151x181 | 12 845 | 100 661 | 1 | 0 | 12 845 | C |
| 201x241 | 22 836 | 312 673 | 1 | 0 | 22 836 | C |

Conclusion : les 46 Mondres du stress test ne sont pas robustes. Quand la grille est traitee par offsets reguliers, le cas \(101\times121,\delta=0.05\) devient une seule composante.

Le diagnostic le plus probable est un effet de seuil/discretisation autour de \(\delta=0.05\), proche du pas vertical de la grille \(101\times121\). Une petite difference de traitement numerique peut inclure ou exclure les liens verticaux. Quand ces liens sont inclus, les bandes se reconnectent.

## 5. Changement avec \(\delta\)

La fragmentation depend fortement du rapport entre \(\delta\) et les pas de grille \(\Delta x,\Delta y\).

### Grille 51x61

| \(\delta\) | Mondres | interpretation |
|---:|---:|---|
| 0.02 | 1 431 | artefact evident : zero arete |
| 0.03 | 1 431 | artefact evident : zero arete |
| 0.04 | 1 431 | artefact evident : zero arete |
| 0.05 | 55 | fragmentation numerique interessante |
| 0.10 | 55 | encore fragmente, mais lie a la structure de grille |

### Grille 101x121

| \(\delta\) | Mondres | interpretation |
|---:|---:|---|
| 0.02 | 5 706 | artefact evident : zero arete |
| 0.03 | 109 | fragmentation numerique interessante |
| 0.04 | 109 | fragmentation numerique interessante |
| 0.05 | 1 | region reconnectee |
| 0.10 | 1 | region surconnectee |

### Grille 201x241

| \(\delta\) | Mondres | interpretation |
|---:|---:|---|
| 0.02 | 217 | fragmentation numerique interessante |
| 0.03 | 1 | region reconnectee |
| 0.05 | 1 | region surconnectee |
| 0.10 | 1 | region surconnectee |

Plus la grille est fine, plus un meme \(\delta\) absolu connecte de voisins. C'est pourquoi une fragmentation observee a une resolution peut disparaitre a une resolution plus fine.

## 6. Les 46 Mondres precedents sont-ils robustes ?

Non.

Le stress test precedent avait produit 46 Mondres pour :

```text
grille = 101x121
distance = theta_log
epsilon = 0.50
delta = 0.05
```

Le test de robustesse donne pour le meme cas :

```text
Mondres = 1
```

Cette difference indique que les 46 Mondres precedents venaient probablement d'un artefact numerique : seuil exactement place sur une distance de voisinage, flottants, ou traitement des paires au bord de \(\delta\).

En pratique, \(\delta=0.05\) est trop proche du pas vertical de la grille \(101\times121\). Si les voisins verticaux sont exclus, on obtient des bandes fragmentees. S'ils sont inclus, tout se reconnecte.

## 7. Origine principale de la fragmentation

La fragmentation vient surtout de l'interaction entre :

1. la distance `theta_log` ;
2. le seuil \(\delta\) ;
3. les pas de grille \(\Delta x,\Delta y\).

Elle ne vient pas d'une frontiere physique dans le modele, car le score \(\kappa_a\) reste lisse et centré. Les composantes apparaissent quand \(\delta\) connecte certains voisins de grille mais pas d'autres.

La fragmentation est donc davantage une topologie de discretisation qu'une topologie du modele continu.

## 8. Distance `grid_normalized`

La distance `grid_normalized` donne une interpretation plus stable.

Resultat :

```text
toutes les resolutions et tous les delta_grid testes donnent 1 seul Mondre
```

Meme avec :

```latex
\delta_{\text{grid}}=1.01
```

les voisins directs de grille sont connectes, et la region admissible forme une seule composante.

Cela confirme que la region admissible du modele-jouet est topologiquement connectee quand on raisonne en voisinage de grille coherent.

## 9. Classification des resultats

Le script classe les cas en trois categories.

### A — Artefact evident

Exemples :

- \(51\times61\), `theta_log`, \(\delta=0.02\), \(\delta=0.03\), \(\delta=0.04\) ;
- \(101\times121\), `theta_log`, \(\delta=0.02\).

Signes :

- zero arete ou presque ;
- presque tous les points sont singletons ;
- nombre de Mondres proche du nombre de modeles admissibles.

Ces cas mesurent surtout l'insuffisance du seuil par rapport au pas de grille.

### B — Fragmentation numerique interessante

Exemples :

- \(51\times61\), `theta_log`, \(\delta=0.05\) : 55 Mondres ;
- \(101\times121\), `theta_log`, \(\delta=0.03\) : 109 Mondres ;
- \(151\times181\), `theta_log`, \(\delta=0.02\) : 163 Mondres ;
- \(201\times241\), `theta_log`, \(\delta=0.02\) : 217 Mondres.

Ces cas ont peu de singletons et plusieurs composantes de taille significative. Ils sont numeriquement interessants, mais ils restent dependants du pas de grille. Ils ne constituent pas une preuve de structure physique.

### C — Region surconnectee

Exemples :

- toutes les resolutions avec `grid_normalized` ;
- `theta_log` avec \(\delta\) assez grand, par exemple \(\delta=0.05\) en grille \(101\times121\) dans le recalcul robuste ;
- `theta_log` avec \(\delta=0.10\) a toutes les resolutions.

Signes :

- un seul Mondre ;
- beaucoup d'aretes ;
- plus grand Mondre egal au nombre total de modeles admissibles.

Ces cas montrent que le modele-jouet continu est connecte quand le voisinage est assez permissif.

## 10. Implications pour v0.3

La v0.3 ne doit pas s'appuyer sur les 46 Mondres du stress test comme resultat stable.

Pour obtenir des frontieres plus significatives, il faudra :

1. introduire des contraintes inspirees directement d'Adams 2008/2015 ;
2. remplacer les indicateurs trop lisses par des criteres avec vrais regimes d'exclusion ;
3. tester les resultats a plusieurs resolutions de grille ;
4. eviter les seuils places exactement sur un pas de grille ;
5. distinguer systematiquement distances en coordonnees physiques et distances en pas de grille ;
6. rapporter les singletons et la taille du plus grand composant pour detecter les artefacts.

## 11. Ce que ces resultats signifient

Ces resultats montrent que :

- la fragmentation multiple observee precedemment n'est pas robuste telle quelle ;
- la distance `theta_log` peut creer des bandes ou fragments selon le pas de grille ;
- la distance `grid_normalized` reconnecte l'espace et revele une region admissible continue ;
- le modele-jouet v0.2 reste topologiquement simple ;
- les Mondres multiples actuels sont surtout des objets numeriques de discretisation.

## 12. Ce que ces resultats ne signifient pas

Ces resultats ne signifient pas :

- que les Mondres sont des univers reels ;
- qu'une fragmentation numerique correspond a une fragmentation physique ;
- qu'il existe des passages entre univers ;
- que la v0.2 fournit une conclusion cosmologique ;
- que les indicateurs-jouets sont des lois physiques.

Une fragmentation robuste numeriquement ne suffirait pas a faire une conclusion physique. Elle serait seulement un meilleur candidat pour une investigation avec des contraintes plus serieuses.

## 13. Conclusion

Les 46 Mondres du stress test ne sont pas robustes. Ils disparaissent lorsque l'on controle explicitement le pas de grille. La distance `grid_normalized` donne une interpretation plus stable : la region admissible est connectee pour toutes les resolutions testees.

La conclusion la plus prudente est donc :

> La v0.2 est topologiquement trop simple. Les fragmentations observees avec `theta_log` sont principalement des effets de seuil et de resolution. Pour une v0.3, il faudra introduire des contraintes physiques plus structurees dans le plan \((\alpha,\alpha_G)\), notamment inspirees d'Adams 2008/2015.

## 14. Commande de reproduction

Depuis la racine du repo :

```powershell
cd C:\Users\Bonjour\Desktop\Unite_137_Manifesto_v0_1
& 'C:\Users\Bonjour\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe' notebooks_v0_2\04_grid_robustness_test.py
```

