# Livre blanc v0.2 — Unite 137

## Resume

Unite 137 v0.2 propose un cadre de recherche computationnelle limite a un modele-jouet a deux parametres :

```latex
\theta=(\alpha,\alpha_G).
```

Chaque point \(\theta\) represente une configuration simplifiee de deux constantes sans dimension. Le projet associe a ce point un modele d'univers \(\omega_\theta\), calcule des indicateurs normalises, puis regroupe les modeles admissibles et proches en familles appelees **Mondres**.

Cette version est volontairement modeste. Elle sert a rendre le projet plus rigoureux, plus pedagogique et plus calculable.

## 1. Science etablie

La constante de structure fine est :

```latex
\alpha=\frac{e^2}{4\pi\varepsilon_0\hbar c}.
```

Son inverse vaut environ :

```latex
\alpha^{-1}\approx137.036.
```

La constante gravitationnelle sans dimension entre deux protons est :

```latex
\alpha_G=\frac{Gm_p^2}{\hbar c}.
```

Ces deux quantites sont sans dimension. Elles permettent donc de comparer des modeles sans dependre du metre, du kilogramme ou de la seconde.

## 2. Modele-jouet v0.2

On definit :

```latex
\Theta \subset \mathbb R_+^2
```

et :

```latex
\theta=(\alpha,\alpha_G)\in\Theta.
```

Chaque \(\theta\) definit un modele d'univers :

```latex
\omega_\theta.
```

L'ensemble des modeles etudies est :

```latex
\Omega=\{\omega_\theta\mid\theta\in\Theta\}.
```

En v0.2, \(\Omega\) n'est pas une preuve que ces univers existent. C'est seulement la collection des modeles que l'on calcule.

## 3. Observables simplifiees

On definit une fonction :

```latex
F:\Theta\to\mathcal O
```

avec :

```latex
F(\theta)=
(I_a(\theta),I_s(\theta),I_p(\theta)).
```

Les trois indicateurs sont normalises entre 0 et 1 :

- \(I_a\) : indicateur de stabilite atomique simplifiee ;
- \(I_s\) : indicateur de stabilite stellaire simplifiee ;
- \(I_p\) : indicateur de plausibilite de structures planétaires simplifiees.

Ces indicateurs ne sont pas encore des resultats physiques complets. Ce sont des outils de modele-jouet.

## 4. Score de coherence

On definit :

```latex
\kappa:\Theta\to[0,1]
```

par la moyenne :

```latex
\kappa(\theta)
=
\frac{I_a(\theta)+I_s(\theta)+I_p(\theta)}{3}.
```

Un modele est admissible au seuil \(\varepsilon\) si :

```latex
\operatorname{Adm}_\varepsilon(\omega_\theta)=1
\Longleftrightarrow
\kappa(\theta)\ge\varepsilon.
```

L'ensemble admissible est :

```latex
\Omega_\kappa^\varepsilon
=
\{\omega_\theta\in\Omega\mid \kappa(\theta)\ge\varepsilon\}.
```

## 5. Distance

Dans l'espace des indicateurs, on definit une distance simple :

```latex
d_{\mathcal O}(x,y)
=
\frac{1}{3}\sum_{r=1}^{3}|x_r-y_r|.
```

Pour deux modeles \(\omega_{\theta_i}\) et \(\omega_{\theta_j}\), la distance induite est :

```latex
\Delta_\Omega(\omega_{\theta_i},\omega_{\theta_j})
=
d_{\mathcal O}(F(\theta_i),F(\theta_j)).
```

Si deux parametres differents donnent exactement les memes indicateurs, alors \(\Delta_\Omega\) vaut 0 entre deux modeles differents. Donc \(\Delta_\Omega\) est en general une **pseudo-distance**, pas forcement une vraie distance.

## 6. Mondres

On fixe deux seuils :

- \(\varepsilon\), seuil minimal de coherence ;
- \(\delta\), seuil maximal de distance entre deux voisins.

On relie deux modeles admissibles si :

```latex
\Delta_\Omega(\omega_{\theta_i},\omega_{\theta_j})\le\delta.
```

Deux modeles sont dans le meme Mondre s'il existe une chaine finie de modeles admissibles qui les relie, chaque etape ayant une distance inferieure ou egale a \(\delta\). Les chaines de longueur 0 sont autorisees, donc tout modele admissible est relie a lui-meme.

Un Mondre est alors :

```latex
\mathfrak M_k^{\delta,\varepsilon}
=
[\omega_k]_{\sim_{\delta,\varepsilon}}.
```

En langage simple : un Mondre est un groupe de modeles qui tiennent assez bien debout et qui se ressemblent assez pour etre relies de proche en proche.

## 7. Conjecture v0.2

La conjecture minimale est :

> Dans certains modeles-jouets, les points admissibles de \(\Omega_\kappa^\varepsilon\) peuvent former des regions connectees non triviales.

Cette conjecture ne dit pas que les Mondres existent dans la realite. Elle dit seulement qu'il peut etre interessant de chercher des structures de cluster dans un espace parametrique.

## 8. Ce que la v0.2 doit produire

Le livrable technique minimal est :

- une grille de valeurs \((\alpha,\alpha_G)\) ;
- trois indicateurs normalises ;
- un score \(\kappa\) ;
- un seuil \(\varepsilon\) ;
- une distance \(\Delta_\Omega\) ;
- un seuil \(\delta\) ;
- les composantes connexes du graphe obtenu.

## 9. Phrase de synthese

Unite 137 v0.2 ne cherche pas encore une grande theorie.  
Elle construit une petite machine propre : parametres, indicateurs, score, distance, clusters.

