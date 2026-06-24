# Table affirmation / statut / source necessaire / fichier

Cette table sert a eviter qu'une definition interne ou un modele-jouet soit presente comme un fait etabli.

| Affirmation | Statut | Source necessaire | Fichier |
|---|---|---|---|
| \(\alpha\) est la constante de structure fine. | Science etablie | CODATA/NIST, manuel de physique atomique | `02_LIVRE_BLANC/livre_blanc_unite_137_v0_2.md` |
| \(\alpha^{-1}\approx137.036\). | Valeur experimentale recommandee | CODATA/NIST, rapport CODATA 2022 | `02_LIVRE_BLANC/livre_blanc_unite_137_v0_2.md` |
| \(\alpha_G=Gm_p^2/(\hbar c)\) est une constante gravitationnelle sans dimension protonique. | Definition standard | Adams 2008, Adams 2015, references sur constantes sans dimension | `03_FORMALISME_MATHEMATIQUE/definitions_v0_2.tex` |
| Les constantes sans dimension sont preferees pour comparer des modeles physiques. | Science etablie / principe methodologique | Tegmark et al. 2006, Uzan 2011 | `02_LIVRE_BLANC/livre_blanc_unite_137_v0_2.md` |
| Des travaux ont explore des univers alternatifs avec constantes differentes. | Science etablie dans la litterature | Adams 2008, Adams 2015, Adams 2019 | `05_SOURCES/references_v0_2.bib` |
| \(\Theta\subset\mathbb R_+^2\). | Definition interne v0.2 | Aucune source physique ; choix de modele | `03_FORMALISME_MATHEMATIQUE/definitions_v0_2.tex` |
| \(\theta=(\alpha,\alpha_G)\). | Definition interne v0.2 | Aucune source physique ; choix de perimetre | `03_FORMALISME_MATHEMATIQUE/definitions_v0_2.tex` |
| \(\omega_\theta\) est le modele d'univers associe a \(\theta\). | Definition interne | Aucune source physique ; notation du projet | `03_FORMALISME_MATHEMATIQUE/definitions_v0_2.tex` |
| \(\Omega=\{\omega_\theta\mid\theta\in\Theta\}\). | Definition interne | Aucune source physique ; construction mathematique | `03_FORMALISME_MATHEMATIQUE/definitions_v0_2.tex` |
| \(F(\theta)=(I_a,I_s,I_p)\). | Modele-jouet | Justification future par Adams 2008/2015 ; actuellement choix pedagogique | `04_MODELE_JOUET_ALPHA_ALPHA_G/modele_jouet_calculable.md` |
| Les indicateurs \(I_a,I_s,I_p\) sont normalises dans \([0,1]\). | Modele-jouet | Source methodologique sur normalisation si publication | `04_MODELE_JOUET_ALPHA_ALPHA_G/modele_jouet_calculable.md` |
| \(\kappa(\theta)\) est la moyenne des trois indicateurs. | Modele-jouet | Aucune source physique ; choix transparent a tester | `02_LIVRE_BLANC/livre_blanc_unite_137_v0_2.md` |
| \(\operatorname{Adm}_\varepsilon(\omega_\theta)=1\) si \(\kappa(\theta)\ge\varepsilon\). | Definition interne | Aucune source physique ; definition de seuil | `03_FORMALISME_MATHEMATIQUE/definitions_v0_2.tex` |
| \(d_{\mathcal O}\) est une distance moyenne \(L^1\) normalisee. | Definition mathematique / modele-jouet | Source mathematique sur normes si necessaire | `03_FORMALISME_MATHEMATIQUE/definitions_v0_2.tex` |
| \(\Delta_\Omega\) peut etre une pseudo-distance si \(F\) identifie deux modeles differents. | Mathematiques | Source mathematique sur pseudo-metriques ; preuve directe possible | `03_FORMALISME_MATHEMATIQUE/definitions_v0_2.tex` |
| Les Mondres sont des classes d'equivalence par chaines. | Definition interne mathematique | Graphes / composantes connexes ; preuve fournie localement | `03_FORMALISME_MATHEMATIQUE/relation_mondres_corrigee.md` |
| Les Mondres existent peut-etre comme regions interessantes dans certains modeles. | Conjecture | A tester par simulations ; pas de source comme preuve | `02_LIVRE_BLANC/livre_blanc_unite_137_v0_2.md` |
| La v0.2 ne prouve pas l'existence d'univers paralleles. | Limite explicite | Aucune source ; clarification epistemique | `02_LIVRE_BLANC/ce_que_le_modele_ne_dit_pas.md` |
| Crazy Genius et les symboles visuels chinois sont des elements d'identite ou de fiction. | Fiction / identite | Aucune source scientifique | `01_MANIFESTE_IDENTITE/manifeste_identite_v0_2.md` |

## Priorite de sourcage

Pour une prepublication, les affirmations a sourcer en premier sont :

1. valeur CODATA/NIST de \(\alpha^{-1}\) ;
2. definition et usage de \(\alpha_G\) ;
3. travaux de Adams sur les variations de \(\alpha\) et \(\alpha_G\) ;
4. justification des constantes sans dimension ;
5. methodes de clustering par graphe de voisinage et composantes connexes.
