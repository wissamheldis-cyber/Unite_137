# V0.3 RESEARCH PLAN — Unite 137

Date : 2026-06-24

## 1. Objectif v0.3

La v0.3 doit transformer le modele-jouet v0.2 en modele plus structure, toujours limite au plan :

```latex
\theta=(\alpha,\alpha_G).
```

Objectif : remplacer progressivement les indicateurs lisses par des contraintes mieux reliees a la litterature, puis tester si des frontieres et composantes robustes apparaissent.

## 2. Contraintes inspirees d'Adams 2008/2015

Priorite : relire et extraire des contraintes operationnelles depuis :

- Fred C. Adams, 2008, *Stars In Other Universes* ;
- Fred C. Adams, 2015, *Constraints on Alternate Universes*.

Les contraintes candidates doivent rester dans le perimetre \((\alpha,\alpha_G)\), sans introduire \(\Lambda\), \(Q\), \(\eta\) ou autres parametres avances.

## 3. Remplacer les indicateurs trop lisses

La v0.2 utilise des indicateurs continus, symetriques et tres lisses. Ils produisent une region admissible connectee.

La v0.3 doit tester des indicateurs plus structures :

- contraintes avec seuils ;
- contraintes par inegalites ;
- zones d'exclusion ;
- regimes acceptes/refuses ;
- scores hybrides entre binaire et continu.

Important : ces contraintes doivent etre marquees comme modeles-jouets sauf si elles sont directement reprises et justifiees depuis une source.

## 4. Introduire de vraies zones d'exclusion

La v0.3 doit distinguer :

- faible score ;
- exclusion stricte ;
- zone incertaine ;
- zone admissible.

Une zone d'exclusion stricte peut etre codee comme :

```latex
\operatorname{Adm}=0
```

meme si certains indicateurs restent eleves.

Objectif : eviter que la moyenne de trois indicateurs reconnecte artificiellement tout l'espace.

## 5. Robustesse par defaut

Toute fragmentation candidate doit etre testee par defaut sur plusieurs resolutions :

- 51x61 ;
- 101x121 ;
- 151x181 ;
- 201x241.

Un resultat ne doit pas etre appele "Mondres multiples robustes" s'il disparait totalement quand la resolution change.

## 6. Eviter les seuils places sur un pas de grille

La v0.2 a montre qu'un seuil \(\delta\) proche d'une distance de voisinage de grille peut produire une fragmentation artificielle.

Regle v0.3 :

- calculer \(\Delta x\) et \(\Delta y\) ;
- signaler si \(\delta\) est proche de \(\Delta x\), \(\Delta y\) ou d'une diagonale de grille ;
- tester des valeurs legerement au-dessus et au-dessous ;
- eviter de conclure a partir d'une seule valeur de seuil.

## 7. Distinguer les distances

La v0.3 doit toujours distinguer :

1. distance observable \(d_{\mathcal O}\) ;
2. distance parametrique \(d_\Theta\) ;
3. distance normalisee par grille \(d_{\text{grid}}\) ;
4. distance hybride, si elle est utilisee.

Chaque distance repond a une question differente :

- \(d_{\mathcal O}\) : les modeles se ressemblent-ils selon les indicateurs ?
- \(d_\Theta\) : les points sont-ils proches dans le plan \((\alpha,\alpha_G)\) ?
- \(d_{\text{grid}}\) : la connectivite est-elle stable par rapport a la discretisation ?
- distance hybride : compromis a justifier explicitement.

## 8. Criteres de robustesse avant de parler de Mondres multiples

Avant de parler de Mondres multiples, exiger :

- plusieurs composantes de taille significative ;
- peu de singletons ;
- stabilite qualitative sur plusieurs resolutions ;
- stabilite sur un intervalle de \(\delta\), pas une valeur unique ;
- absence de seuil place exactement sur un pas de grille ;
- justification physique ou semi-physique des zones d'exclusion ;
- comparaison entre distance observable et distance parametrique.

## 9. Classification obligatoire

Chaque fragmentation doit etre classee :

### A — Artefact evident

- trop de singletons ;
- zero arete ou presque ;
- nombre de composantes proche du nombre de points ;
- disparition brutale quand la grille change.

### B — Fragmentation numerique interessante

- plusieurs composantes de taille significative ;
- peu de singletons ;
- stabilite approximative sur plusieurs resolutions ;
- sensibilite raisonnable a \(\delta\).

### C — Region surconnectee

- un seul Mondre ;
- trop d'aretes ;
- \(\delta\) trop permissif ;
- distance qui cree des raccourcis.

## 10. Livrables v0.3 proposes

- `notebooks_v0_3/01_adams_constraints_extraction.md`
- `notebooks_v0_3/02_alpha_alpha_G_constraints.py`
- `outputs_v0_3/constraint_maps.csv`
- `outputs_v0_3/robust_mondres_candidates.csv`
- `V0_3_TECHNICAL_REPORT.md`
- `V0_3_ROBUSTNESS_REPORT.md`

## 11. Regle epistemique

Meme si une fragmentation devient robuste numeriquement, elle ne devra pas etre presentee comme une preuve physique.

Formulation autorisee :

> Dans ce modele-jouet contraint, plusieurs composantes connexes robustes apparaissent selon les criteres numeriques retenus.

Formulation interdite :

> Les Mondres existent physiquement.

