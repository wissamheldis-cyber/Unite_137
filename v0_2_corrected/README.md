# Unite 137 v0.2 corrected

Statut : version de travail corrigee, centree sur un modele-jouet calculable.  
Perimetre scientifique v0.2 : uniquement deux parametres sans dimension :

```latex
\theta=(\alpha,\alpha_G)
```

Cette version ne remplace pas la v0.1. Elle propose une base plus stricte, plus pedagogique et plus facilement transformable en notebook.

## Intention

Unite 137 v0.2 construit un petit atlas de modeles d'univers parametriques. Chaque modele est un point dans un plan de deux constantes sans dimension :

- \(\alpha\), constante de structure fine ;
- \(\alpha_G = Gm_p^2/(\hbar c)\), constante gravitationnelle sans dimension entre deux protons.

Le but n'est pas de prouver l'existence d'univers paralleles. Le but est de tester une methode :

1. choisir un point \(\theta=(\alpha,\alpha_G)\) ;
2. associer a ce point un modele \(\omega_\theta\) ;
3. calculer trois indicateurs normalises ;
4. calculer un score de coherence \(\kappa(\theta)\) ;
5. garder les modeles admissibles ;
6. relier les modeles proches ;
7. appeler Mondres les composantes connexes obtenues.

## Lecture conseillee

1. `00_START_HERE/project_map_v0_2.md`
2. `02_LIVRE_BLANC/livre_blanc_unite_137_v0_2.md`
3. `03_FORMALISME_MATHEMATIQUE/definitions_v0_2.tex`
4. `04_MODELE_JOUET_ALPHA_ALPHA_G/modele_jouet_calculable.md`
5. `02_LIVRE_BLANC/exemple_pedagogique_3_univers.md`
6. `05_SOURCES/affirmations_sources_v0_2.md`

## Regle de separation

La v0.2 separe cinq statuts :

| Statut | Sens |
|---|---|
| Science etablie | Resultat ou definition standard de physique/mathematiques, a sourcer. |
| Modele-jouet | Approximation volontaire pour tester une methode. |
| Definition interne | Choix de notation ou de structure propre au projet. |
| Conjecture | Idee a tester, non demontree. |
| Fiction / identite | Couche narrative ou visuelle, sans valeur de preuve. |

## Hors perimetre v0.2

La v0.2 ne developpe pas :

- les passages physiques entre Mondres ;
- Atom et Davenport dans la partie scientifique ;
- les operateurs narratifs ;
- \(\Lambda\), \(Q\), \(\eta\), \(\mu_e\) ou d'autres constantes avancees ;
- les caracteres chinois comme notation academique principale.

