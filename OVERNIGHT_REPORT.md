# OVERNIGHT_REPORT

Date : 2026-06-24

## 1. Fichiers crees

- `SOURCING_REPORT_v0_2.md`
- `TECHNICAL_REPORT_v0_2.md`
- `OVERNIGHT_REPORT.md`
- `notebooks_v0_2/01_modele_jouet_alpha_alpha_G.py`
- `outputs_v0_2/models.csv`
- `outputs_v0_2/admissible_models.csv`
- `outputs_v0_2/mondres.csv`
- `outputs_v0_2/summary.json`
- `outputs_v0_2/map_admissible_models.png`
- `outputs_v0_2/map_mondres.png`

## 2. Fichiers modifies

- `.gitignore`

Modification : ajout de `outputs_v0_2/.matplotlib_cache/` pour eviter de suivre le cache local de Matplotlib.

## 3. Sources verifiees

- NIST Fundamental Physical Constants : https://physics.nist.gov/constants
- CODATA 2022 : https://arxiv.org/abs/2409.03787
- Fred C. Adams 2008 : https://arxiv.org/abs/0807.3697
- Fred C. Adams 2015 : https://arxiv.org/abs/1511.06958
- Jean-Philippe Uzan 2011 : https://arxiv.org/abs/1009.5514
- Moss, Narimani & Scott 2010 : https://arxiv.org/abs/1004.2066
- NetworkX connected components : https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.components.connected_components.html

## 4. Sources a verifier

- Ligne NIST directe pour \(\alpha^{-1}\), avec valeur exacte et incertitude.
- Source de manuel pour la formule SI de \(\alpha\).
- Source de graph theory academique pour remplacer/completer NetworkX dans une publication.

## 5. Resultats du script

Resume extrait de `outputs_v0_2/summary.json` :

| Resultat | Valeur |
|---|---:|
| modeles generes | 12 221 |
| modeles admissibles | 3 655 |
| aretes du graphe de voisinage | 1 595 558 |
| Mondres trouves | 1 |
| taille du plus grand Mondre | 3 655 |
| \(\varepsilon\) | 0.60 |
| \(\delta\) | 0.10 |
| NetworkX disponible | false |

Le script a produit un seul Mondre avec les seuils actuels.

## 6. Commandes pour reproduire

Depuis la racine du repo :

```powershell
& 'C:\Users\Bonjour\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe' notebooks_v0_2\01_modele_jouet_alpha_alpha_G.py
```

Les sorties sont ecrites dans :

```text
outputs_v0_2/
```

## 7. Prochaines corrections recommandees

1. Ajouter une option CLI au script pour modifier \(A\), \(G\), \(B\), \(\varepsilon\), \(\delta\), `n_alpha`, `n_alpha_G`.
2. Ajouter un notebook `.ipynb` qui explique les cellules pas a pas.
3. Tester une grille de valeurs de \(\delta\) pour voir quand le nombre de Mondres change.
4. Remplacer progressivement les indicateurs-jouets par des contraintes inspirees explicitement d'Adams 2008/2015.
5. Ajouter une source de manuel pour la definition SI de \(\alpha\).
6. Ajouter une reference mathematique academique pour composantes connexes et graphes de voisinage.
7. Decider si les sorties `outputs_v0_2/` doivent etre versionnees dans GitHub ou regenerees localement.

## Next Step — Sensitivity Analysis

Fichiers ajoutes :

- `notebooks_v0_2/02_sensitivity_analysis.py`
- `outputs_v0_2/sensitivity_results.csv`
- `outputs_v0_2/sensitivity_summary.json`
- `outputs_v0_2/sensitivity_heatmap_mondres.png`
- `SENSITIVITY_REPORT_v0_2.md`

Seuils testes :

```latex
\varepsilon \in \{0.50,0.60,0.70,0.80,0.90\}
```

```latex
\delta \in \{0.02,0.05,0.08,0.10,0.15,0.20\}
```

Resultat principal :

| Grandeur | Valeur |
|---|---:|
| combinaisons testees | 30 |
| nombre maximal de Mondres observe | 1 |
| cas fragmentes | 0 |
| cas a un seul Mondre | 30 |

Interpretation prudente :

Le modele-jouet actuel produit une region admissible connectee pour tous les seuils testes. Cela vient probablement de la continuite des indicateurs-jouets, de l'absence de zones interdites internes, et de la densite de la grille. Ce resultat ne prouve rien sur des univers physiques ; il indique seulement que la v0.2 actuelle ne produit pas d'archipel de composantes avec ces parametres.

Commande de reproduction :

```powershell
& 'C:\Users\Bonjour\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe' notebooks_v0_2\02_sensitivity_analysis.py
```
