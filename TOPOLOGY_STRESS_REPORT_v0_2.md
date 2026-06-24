# TOPOLOGY_STRESS_REPORT v0.2

Date : 2026-06-24

Script execute :

```text
notebooks_v0_2/03_topology_stress_test.py
```

Outputs :

- `outputs_v0_2/topology_stress_results.csv`
- `outputs_v0_2/topology_stress_summary.json`
- `outputs_v0_2/topology_heatmap_components.png`
- `outputs_v0_2/topology_heatmap_largest_component.png`
- `outputs_v0_2/topology_example_multiple_mondres.png`

## 1. Perimetre

Le stress test reste strictement dans le cadre v0.2 :

```latex
\theta=(\alpha,\alpha_G).
```

Il ne developpe pas \(\Lambda\), \(Q\), \(\eta\), Atom, Davenport, ni les passages physiques.

Les resultats sont des resultats de graphe dans un modele-jouet. Ils ne prouvent pas l'existence d'univers paralleles, ni l'existence physique des Mondres.

## 2. Scores compares

Trois definitions de score ont ete testees :

```latex
\kappa_a=\frac{I_a+I_s+I_p}{3}
```

```latex
\kappa_g=(I_aI_sI_p)^{1/3}
```

```latex
\kappa_m=\min(I_a,I_s,I_p)
```

Une regle d'admissibilite plus stricte a aussi ete testee :

```latex
\operatorname{Adm}=1
\Longleftrightarrow
\kappa\ge\varepsilon
\quad\text{et}\quad
\min(I_a,I_s,I_p)\ge\varepsilon_{\min}
```

avec :

```latex
\varepsilon_{\min}\in\{0.0,0.2,0.4,0.6\}.
```

## 3. Distances comparees

Trois distances ont ete comparees :

1. distance observable actuelle sur \((I_a,I_s,I_p)\) ;
2. distance parametrique logarithmique :

```latex
d_\Theta((x_i,y_i),(x_j,y_j))
=
\sqrt{(x_i-x_j)^2+(y_i-y_j)^2}
```

3. distance hybride :

```latex
d_H=0.5d_{\mathcal O}+0.5d_\Theta^{norm}.
```

Dans le script :

```latex
d_\Theta^{norm}
=
\frac{d_\Theta}{\sqrt{2^2+6^2}}.
```

Le denominateur correspond a la diagonale totale de la grille testee, car \(x\in[-1,1]\) et \(y\in[-3,3]\).

## 4. Resultats globaux

Le stress test couvre :

| Grandeur | Valeur |
|---|---:|
| combinaisons testees | 1 296 |
| cas a un seul composant | 820 |
| cas fragmentes | 476 |
| cas fragmentes avec plus d'un Mondre de taille > 10 | 104 |

Le cas baseline de la v0.2 reste :

| Score | \(\varepsilon_{\min}\) | Distance | \(\varepsilon\) | \(\delta\) | admissibles | aretes | Mondres |
|---|---:|---|---:|---:|---:|---:|---:|
| moyenne arithmetique | 0.0 | observable | 0.60 | 0.10 | 3 655 | 1 595 558 | 1 |

## 5. Pourquoi le modele actuel produit toujours 1 Mondre

Le modele actuel produit 1 seul Mondre pour trois raisons principales.

Premiere raison : les indicateurs \(I_a\), \(I_s\), \(I_p\) sont lisses. Ils diminuent progressivement autour du centre \((x,y)=(0,0)\). Ils ne creent pas de trous internes, de bandes interdites ou de regimes separes.

Deuxieme raison : la distance observable actuelle compare seulement les indicateurs. Deux points eloignes dans le plan \((x,y)\) peuvent avoir des indicateurs tres proches, voire identiques par symetrie. Cela cree des raccourcis dans le graphe.

Troisieme raison : \(\delta=0.10\) est permissif pour l'espace observable. Au run baseline, il cree 1 595 558 aretes entre 3 655 modeles admissibles. Le graphe est donc massivement connecte.

Conclusion : le Mondre unique de la baseline est un resultat attendu du modele-jouet actuel. Ce n'est pas une conclusion physique.

## 6. Une autre definition de \(\kappa\) fragmente-t-elle l'espace ?

Changer \(\kappa\) modifie le nombre de modeles admissibles, mais ne suffit pas a lui seul a creer une topologie riche.

Pour le cas comparable a la baseline \((\varepsilon=0.60,\delta=0.10,\varepsilon_{\min}=0)\), les trois scores restent connectes :

| Score | Distance | modeles admissibles | Mondres |
|---|---|---:|---:|
| moyenne arithmetique | observable | 3 655 | 1 |
| moyenne geometrique | observable | 3 301 | 1 |
| score minimum | observable | 1 920 | 1 |

Le score minimum est le plus strict : il garde moins de points. Mais tant que la distance et le seuil restent permissifs, il ne casse pas l'espace en plusieurs composantes.

## 7. Une distance differente change-t-elle la topologie ?

Oui. La distance change fortement la topologie du graphe.

### Distance observable

La distance observable peut fragmenter quand \(\delta\) devient tres petit.

Exemple non trivial :

| Score | \(\varepsilon_{\min}\) | \(\varepsilon\) | \(\delta\) | admissibles | aretes | Mondres | plus grand Mondre |
|---|---:|---:|---:|---:|---:|---:|---:|
| moyenne arithmetique | 0.0 | 0.50 | 0.01 | 5 706 | 41 846 | 20 | 4 533 |

Mais cette fragmentation reste dominee par un grand composant. Elle indique une sensibilite numerique, pas une structure physique demontree.

### Distance parametrique logarithmique

La distance \(d_\Theta\) est celle qui fragmente le plus clairement l'espace en composantes spatiales dans le plan \((x,y)\).

Exemple choisi pour l'image :

| Score | \(\varepsilon_{\min}\) | Distance | \(\varepsilon\) | \(\delta\) | admissibles | aretes | Mondres | plus grand Mondre |
|---|---:|---|---:|---:|---:|---:|---:|---:|
| moyenne arithmetique | 0.0 | \(d_\Theta\) | 0.50 | 0.05 | 5 706 | 14 292 | 46 | 307 |

Ce cas produit 44 Mondres de taille superieure a 10. Il est plus interessant visuellement, mais il depend fortement du pas de grille.

### Distance hybride

La distance hybride fragmente surtout au seuil le plus petit :

```latex
\delta=0.005.
```

Mais cette fragmentation est essentiellement de la poussiere numerique : beaucoup de singletons ou de tres petits groupes.

Exemple :

| Score | \(\varepsilon\) | \(\delta\) | admissibles | aretes | Mondres | singletons |
|---|---:|---:|---:|---:|---:|---:|
| moyenne arithmetique | 0.50 | 0.005 | 5 706 | 283 | 5 499 | 5 392 |

Ce n'est pas un bon candidat v0.3 : il fragmente parce que le seuil est trop petit par rapport a la discretisation.

## 8. Fragments reels ou artefacts de grille ?

Les fragments observes ne doivent pas etre appeles "reels" au sens physique.

Il faut distinguer trois cas :

1. **Artefact de grille evident** : \(\delta\) est plus petit que le pas entre voisins. Exemple : \(d_\Theta\) avec \(\delta=0.005\) donne zero arete et transforme chaque point en composante separee.
2. **Fragmentation numerique non triviale** : \(\delta\) est proche du pas de grille et produit plusieurs groupes de taille significative. Exemple : \(d_\Theta\), \(\delta=0.05\).
3. **Connectivite massive** : \(\delta\) est assez grand pour relier toute la region admissible. Exemple : distance observable avec \(\delta=0.10\).

Le cas le plus interessant pour explorer la topologie est le deuxieme, pas le premier.

## 8 bis. Post-check de robustesse

Le test de robustesse de grille documente dans `GRID_ROBUSTNESS_REPORT_v0_2.md` reclassifie le cas des 46 Mondres observe dans ce stress test.

Le cas concerne etait :

| Score | Distance | \(\varepsilon_{\min}\) | \(\varepsilon\) | \(\delta\) | Grille |
|---|---|---:|---:|---:|---|
| moyenne arithmetique | `theta_log` | 0.0 | 0.50 | 0.05 | 101x121 |

Dans le stress test, ce cas avait produit 46 Mondres. Dans le test de robustesse, le meme cas recalcule avec une methode explicite par offsets de grille donne 1 seul Mondre.

Conclusion de consolidation : le resultat a 46 Mondres ne doit pas etre retenu comme fragmentation robuste. Il doit etre reclasse comme **fragmentation numerique non robuste**, probablement liee au seuil \(\delta\), au pas de grille et au traitement flottant des distances au voisinage exact du seuil.

Ce resultat reste utile comme alerte methodologique : la topologie observee peut changer fortement si un seuil tombe presque exactement sur une distance de voisinage de grille.

## 9. Reglages trop permissifs

Sont trop permissifs :

- distance observable avec \(\delta=0.08\) ou \(\delta=0.10\) ;
- distance hybride avec \(\delta=0.08\) ou \(\delta=0.10\) ;
- en general, tout reglage qui cree un graphe tres dense et un seul composant.

Dans ces cas, les Mondres ne revelent pas une structure fine : le graphe relie presque tout.

## 10. Reglages trop stricts

Sont trop stricts :

- \(d_\Theta\) avec \(\delta=0.005\), car le graphe n'a aucune arete dans le cas maximal ;
- distance hybride avec \(\delta=0.005\), car elle produit surtout des singletons ;
- toute configuration ou le nombre de Mondres est proche du nombre de points admissibles.

Ces reglages mesurent davantage la resolution de la grille que la structure du modele.

## 11. Definition la plus interessante pour v0.3

Pour une v0.3, la piste la plus interessante est :

```text
score : moyenne geometrique ou minimum
distance : distance parametrique logarithmique ou hybride mieux calibree
delta : autour de 0.05 pour dTheta
```

Pourquoi :

- la moyenne geometrique penalise mieux les indicateurs faibles que la moyenne arithmetique ;
- le score minimum force chaque indicateur a rester acceptable ;
- la distance parametrique evite les raccourcis crees par des indicateurs identiques ;
- \(\delta=0.05\) produit des composantes non triviales sans tout reduire a des singletons.

Mais la vraie correction v0.3 devrait surtout rendre \(F(\theta)\) moins lisse et plus physiquement contraint.

## 12. Ce que ces tests signifient

Ces tests montrent que :

- le Mondre unique de la v0.2 vient surtout de choix mathematiques simples ;
- la distance observable actuelle efface une partie de la geometrie du plan \((\alpha,\alpha_G)\) ;
- la distance parametrique revele davantage la discretisation et la geometrie locale ;
- des composantes multiples peuvent apparaitre sans sortir du perimetre \((\alpha,\alpha_G)\), mais leur interpretation reste numerique ;
- la v0.2 est topologiquement trop simple pour produire des Mondres robustes au sens fort.

## 13. Ce que ces tests ne signifient pas

Ces tests ne signifient pas :

- que plusieurs Mondres physiques existent ;
- qu'un Mondre correspond a un univers reel ;
- qu'il existe des passages entre Mondres ;
- que les indicateurs-jouets sont des lois physiques ;
- que la distance parametrique est "la bonne" distance physique ;
- que les fragments observes survivraient a un modele astrophysique plus serieux.

## 14. Conclusion

Le stress test confirme le diagnostic : la v0.2 actuelle est topologiquement trop simple. Elle produit un Mondre unique avec les reglages naturels parce que ses indicateurs sont continus, symetriques et sans zones interdites internes.

Pour une v0.3, il faudrait introduire des contraintes plus structurees, toujours dans le plan \((\alpha,\alpha_G)\) :

- contraintes inspirees directement d'Adams 2008/2015 ;
- seuils physiques plus abrupts ;
- zones d'exclusion explicites ;
- distances qui combinent geometrie parametrique et observables sans creer de raccourcis artificiels ;
- tests de robustesse sur plusieurs resolutions de grille.

La bonne conclusion n'est donc pas "il existe plusieurs Mondres". La bonne conclusion est : **la topologie observee depend fortement du choix de score, de distance, de seuil et de resolution**.
