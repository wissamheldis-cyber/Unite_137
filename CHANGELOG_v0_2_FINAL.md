# CHANGELOG v0.2 FINAL

Date : 2026-06-24

## 1. Fichiers crees pendant la consolidation v0.2

- `notebooks_v0_2/01_modele_jouet_alpha_alpha_G.py`
- `notebooks_v0_2/02_sensitivity_analysis.py`
- `notebooks_v0_2/03_topology_stress_test.py`
- `notebooks_v0_2/04_grid_robustness_test.py`
- `TECHNICAL_REPORT_v0_2.md`
- `SOURCING_REPORT_v0_2.md`
- `SENSITIVITY_REPORT_v0_2.md`
- `TOPOLOGY_STRESS_REPORT_v0_2.md`
- `GRID_ROBUSTNESS_REPORT_v0_2.md`
- `OVERNIGHT_REPORT.md`
- `V0_2_FINAL_SYNTHESIS.md`
- `V0_3_RESEARCH_PLAN.md`

## 2. Outputs crees

- `outputs_v0_2/models.csv`
- `outputs_v0_2/admissible_models.csv`
- `outputs_v0_2/mondres.csv`
- `outputs_v0_2/summary.json`
- `outputs_v0_2/map_admissible_models.png`
- `outputs_v0_2/map_mondres.png`
- `outputs_v0_2/sensitivity_results.csv`
- `outputs_v0_2/sensitivity_summary.json`
- `outputs_v0_2/sensitivity_heatmap_mondres.png`
- `outputs_v0_2/topology_stress_results.csv`
- `outputs_v0_2/topology_stress_summary.json`
- `outputs_v0_2/topology_heatmap_components.png`
- `outputs_v0_2/topology_heatmap_largest_component.png`
- `outputs_v0_2/topology_example_multiple_mondres.png`
- `outputs_v0_2/grid_robustness_results.csv`
- `outputs_v0_2/grid_robustness_summary.json`
- `outputs_v0_2/grid_robustness_components_by_resolution.png`
- `outputs_v0_2/grid_robustness_largest_component_by_resolution.png`
- `outputs_v0_2/grid_robustness_singletons_by_resolution.png`
- `outputs_v0_2/grid_robustness_example_51x61.png`
- `outputs_v0_2/grid_robustness_example_101x121.png`
- `outputs_v0_2/grid_robustness_example_201x241.png`

## 3. Experiences realisees

### Run baseline

- Grille : 101x121.
- Score : moyenne arithmetique.
- Distance : observable.
- \(\varepsilon=0.60\).
- \(\delta=0.10\).
- Resultat : 1 Mondre.

### Analyse de sensibilite

- 30 combinaisons \((\varepsilon,\delta)\).
- Resultat : 30 cas a 1 Mondre.
- Conclusion : le modele naturel reste connecte.

### Stress test topologique

- 1 296 combinaisons.
- Scores : moyenne arithmetique, moyenne geometrique, minimum.
- Distances : observable, theta_log, hybride.
- Resultat brut : plusieurs fragmentations numeriques observees.

### Robustesse de grille

- Resolutions : 51x61, 101x121, 151x181, 201x241.
- Distances : theta_log et grid_normalized.
- Resultat : les fragmentations observees ne sont pas robustes au sens fort.

## 4. Resultats principaux

- Le pipeline v0.2 est executable.
- Le modele baseline produit 12 221 modeles, 3 655 admissibles et 1 Mondre.
- Les indicateurs-jouets lisses produisent principalement une region admissible connectee.
- La distance observable surconnecte facilement l'espace.
- La distance parametrique peut fragmenter, mais cette fragmentation depend fortement du pas de grille.
- La distance normalisee par grille donne une interpretation plus stable et reconnecte l'espace dans tous les cas testes.

## 5. Resultat invalide ou reclasse

Le stress test avait trouve un cas a 46 Mondres :

| Score | Distance | \(\varepsilon_{\min}\) | \(\varepsilon\) | \(\delta\) | Grille |
|---|---|---:|---:|---:|---|
| moyenne arithmetique | theta_log | 0.0 | 0.50 | 0.05 | 101x121 |

Ce resultat est maintenant reclasse.

Statut final :

```text
fragmentation numerique non robuste
```

Raison :

- le test de robustesse de grille ne reproduit pas les 46 Mondres ;
- le meme cas donne 1 Mondre avec controle explicite du pas de grille ;
- le seuil \(\delta=0.05\) est trop proche d'une distance de voisinage de grille ;
- le resultat depend probablement du traitement flottant des distances.

## 6. Conclusion finale v0.2

La v0.2 ne produit pas de Mondres multiples robustes.

Elle produit une base calculable solide :

- definitions claires ;
- script executable ;
- sorties CSV/JSON/PNG ;
- tests de sensibilite ;
- stress test topologique ;
- test de robustesse de grille.

Conclusion prudente :

> Dans le modele-jouet v0.2 limite a \((\alpha,\alpha_G)\), les Mondres multiples observes ne sont pas robustes. Le modele actuel est topologiquement trop simple et principalement connecte. La v0.3 devra introduire des contraintes physiques plus structurees, inspirees notamment d'Adams 2008/2015, avant de discuter de composantes multiples significatives.

## 7. Regles maintenues

- Aucune fragmentation n'est presentee comme physique.
- Aucun resultat n'est presente comme preuve d'univers paralleles.
- Le perimetre reste \((\alpha,\alpha_G)\).
- Les indicateurs restent des indicateurs-jouets.
- Les Mondres restent des composantes connexes dans un modele calculable.

