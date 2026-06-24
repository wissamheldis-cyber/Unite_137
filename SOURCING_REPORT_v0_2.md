# SOURCING_REPORT v0.2

Date : 2026-06-24

Perimetre : verification ciblee des affirmations centrales de la v0.2.  
Regle : aucune source inventee ; quand une precision n'a pas ete directement confirmee, elle est marquee "a verifier".

## Synthese courte

Les sources les plus solides pour la v0.2 sont :

- NIST/CODATA pour les valeurs recommandees des constantes fondamentales ;
- CODATA 2022 pour le cadre recent des valeurs recommandees ;
- Fred C. Adams 2008 et 2015 pour les travaux sur etoiles, planetes et constantes differentes ;
- Jean-Philippe Uzan 2011 pour les constantes variables ;
- NetworkX documentation pour l'usage operationnel des composantes connexes d'un graphe non oriente.

## Table de sourcage

| Affirmation | Statut | Source fiable | Niveau de confiance | Formulation prudente a utiliser |
|---|---|---|---|---|
| \(\alpha^{-1}\approx137.036\). | Valeur recommandee / approximation numerique. | NIST Fundamental Physical Constants indique les valeurs CODATA 2022 et une mise a jour des donnees en mai 2024 : https://physics.nist.gov/constants ; CODATA 2022 : https://arxiv.org/abs/2409.03787 | Haut pour l'approximation \(137.036\). A verifier pour les derniers chiffres et l'incertitude avant publication. | "La valeur recommandee recente de l'inverse de la constante de structure fine est proche de \(137.036\), d'apres CODATA/NIST. Les derniers chiffres et l'incertitude doivent etre cites depuis la table CODATA/NIST utilisee." |
| \(\alpha = e^2/(4\pi\varepsilon_0\hbar c)\) en SI. | Definition standard de la constante de structure fine en SI. | Source directe partiellement verifiee : Moss, Narimani & Scott donnent \(\alpha_e=e^2/(4\pi\epsilon_0\hbar c)\), arXiv:1004.2066, lignes 38-39 : https://arxiv.org/abs/1004.2066 ; a completer par une source de manuel ou NIST detaillee. | Moyen-haut. Formule standard, mais source institutionnelle detaillee a ajouter si publication. | "En unites SI, on ecrit usuellement \(\alpha=e^2/(4\pi\varepsilon_0\hbar c)\)." |
| \(\alpha_G=Gm_p^2/(\hbar c)\). | Definition standard d'un couplage gravitationnel protonique sans dimension. | Adams 2015 definit \(\alpha_G=Gm_p^2/(\hbar c)\) et donne \(\alpha_G\approx5.91\times10^{-39}\) dans notre univers : https://arxiv.org/abs/1511.06958 ; voir aussi Moss et al. 2010 : https://arxiv.org/abs/1004.2066 | Haut. | "On utilise \(\alpha_G=Gm_p^2/(\hbar c)\), couplage gravitationnel sans dimension a l'echelle du proton." |
| Les constantes sans dimension sont preferees pour comparer des modeles physiques. | Principe methodologique solide. | Moss et al. soulignent qu'il faut contraindre des quantites sans dimension pour donner un sens physique aux variations de \(G\), lignes 38-40 : https://arxiv.org/abs/1004.2066 ; Uzan 2011 discute les relations entre constantes et tests de constance : https://arxiv.org/abs/1009.5514 | Haut pour l'idee generale. | "Pour comparer des modeles ou discuter de variations de constantes, il est plus prudent de travailler avec des combinaisons sans dimension." |
| Fred C. Adams a travaille sur des univers alternatifs avec constantes differentes. | Travaux scientifiques publies / preprints arXiv. | Adams 2008 explore la structure stellaire avec constantes differentes : https://arxiv.org/abs/0807.3697 ; Adams 2015 etudie le plan \((\alpha,\alpha_G)\) pour etoiles et planetes habitables : https://arxiv.org/abs/1511.06958 | Haut. | "Les travaux de Fred C. Adams fournissent une base de litterature pour explorer comment certaines constantes peuvent affecter l'existence d'etoiles et de planetes dans des modeles alternatifs." |
| Jean-Philippe Uzan est une reference sur constantes variables, gravitation et cosmologie. | Revue scientifique. | Uzan, "Varying constants, Gravitation and Cosmology", Living Reviews in Relativity, DOI associe 10.12942/lrr-2011-2, arXiv:1009.5514 : https://arxiv.org/abs/1009.5514 | Haut. | "Uzan passe en revue les cadres theoriques et contraintes observationnelles lies aux constantes variables ; la v0.2 ne suppose pas que les constantes varient reellement dans notre univers." |
| Les Mondres peuvent etre definis operationnellement comme composantes connexes d'un graphe de voisinage. | Definition mathematique / choix de modele. | NetworkX documente que les composantes connexes d'un graphe non oriente partitionnent les noeuds en ensembles disjoints connectes, et que l'algorithme repose sur BFS : https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.components.connected_components.html | Haut pour l'operation de graphe ; interne pour le nom "Mondre". | "Dans la v0.2, un Mondre est une composante connexe du graphe non oriente des modeles admissibles relies par \(\Delta_\Omega\le\delta\)." |

## Sources verifiees

1. NIST Fundamental Physical Constants : https://physics.nist.gov/constants  
   Verifie : page NIST des constantes fondamentales, valeurs CODATA 2022, derniere mise a jour de donnees indiquee mai 2024.

2. CODATA 2022 : https://arxiv.org/abs/2409.03787  
   Verifie : rapport "CODATA Recommended Values of the Fundamental Physical Constants: 2022", auteurs Mohr, Newell, Taylor, Tiesinga ; les valeurs sont fondees sur l'ajustement CODATA 2022.

3. Adams 2015 : https://arxiv.org/abs/1511.06958  
   Verifie : etude du plan \((\alpha,\alpha_G)\), etoiles et planetes habitables, contraintes multiples.

4. Adams 2008 : https://arxiv.org/abs/0807.3697  
   Verifie : modele semi-analytique de structure stellaire avec constantes differentes.

5. Uzan 2011 : https://arxiv.org/abs/1009.5514  
   Verifie : revue sur constantes variables, gravitation, cosmologie, contraintes observationnelles.

6. Moss, Narimani & Scott 2010 : https://arxiv.org/abs/1004.2066  
   Verifie : argument clair sur l'importance de quantites sans dimension pour discuter de \(G\), avec \(\alpha_g=Gm_p^2/(\hbar c)\).

7. NetworkX connected components : https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.components.connected_components.html  
   Verifie : composantes connexes d'un graphe non oriente, partition en ensembles disjoints de noeuds, calcul par BFS.

## Sources a verifier avant publication

- Une page NIST directe donnant la ligne exacte de \(\alpha^{-1}\), avec valeur, incertitude et format CODATA.
- Une source de manuel pour la formule SI de \(\alpha=e^2/(4\pi\varepsilon_0\hbar c)\), afin d'eviter de s'appuyer seulement sur un article de discussion.
- Une source de graph theory de reference, par exemple Diestel, pour remplacer ou completer la documentation NetworkX dans un texte academique.

