# Roadmap 90 jours v0.2

## Objectif

Produire une premiere carte reproductible du modele-jouet \((\alpha,\alpha_G)\), avec :

- un notebook ;
- une grille logarithmique ;
- trois indicateurs normalises ;
- un score \(\kappa\) ;
- des Mondres definis comme composantes connexes ;
- une page de limites claires.

## Mois 1 — Nettoyer et sourcer

- Lire Adams 2008.
- Lire Adams 2015.
- Identifier quelles contraintes peuvent inspirer \(I_a\), \(I_s\), \(I_p\).
- Verifier la valeur CODATA/NIST de \(\alpha^{-1}\).
- Documenter \(\alpha_G\).
- Ecrire un glossaire niveau Premiere/Terminale S.

Livrable :

```text
notes_sources_alpha_alpha_G.md
```

## Mois 2 — Notebook minimal

- Creer une grille logarithmique autour de \((\alpha_0,\alpha_{G,0})\).
- Implementer les indicateurs v0.2.
- Calculer \(\kappa\).
- Tester plusieurs seuils \(\varepsilon\).
- Visualiser les points admissibles.

Livrable :

```text
01_modele_jouet_alpha_alpha_G.ipynb
```

## Mois 3 — Distances et Mondres

- Implementer \(d_{\mathcal O}\).
- Construire le graphe des modeles admissibles.
- Tester plusieurs valeurs de \(\delta\).
- Calculer les composantes connexes.
- Visualiser les Mondres.
- Rediger une note : ce qui change quand \(\varepsilon\) et \(\delta\) changent.

Livrable :

```text
Unite_137_v0_2_alpha_alpha_G_report.pdf
```

## Critere de reussite

La v0.2 est reussie si un lecteur peut :

1. comprendre les definitions ;
2. reproduire les calculs ;
3. modifier \(\varepsilon\) et \(\delta\) ;
4. voir les clusters changer ;
5. dire clairement ce que le modele ne prouve pas.

