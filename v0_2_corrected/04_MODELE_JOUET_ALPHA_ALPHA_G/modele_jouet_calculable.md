# Modele-jouet calculable \((\alpha,\alpha_G)\)

## Statut

Ce fichier definit un **modele-jouet**. Il ne pretend pas donner une physique complete.

Son role est de transformer le formalisme en calcul minimal :

```latex
\theta=(\alpha,\alpha_G)
\longmapsto
F(\theta)
\longmapsto
\kappa(\theta)
\longmapsto
\Delta_\Omega
\longmapsto
\mathfrak M_k^{\delta,\varepsilon}.
```

## Parametres

On part de valeurs de reference :

```latex
\alpha_0
```

pour la constante de structure fine observee, et :

```latex
\alpha_{G,0}
```

pour la constante gravitationnelle sans dimension entre deux protons observee.

On explore une grille logarithmique autour de ces valeurs.

## Coordonnees reduites

Pour comparer les variations relatives, on pose :

```latex
x(\theta)=\log_{10}\left(\frac{\alpha}{\alpha_0}\right)
```

et :

```latex
y(\theta)=\log_{10}\left(\frac{\alpha_G}{\alpha_{G,0}}\right).
```

Ainsi :

- \(x=0\) signifie \(\alpha=\alpha_0\) ;
- \(y=0\) signifie \(\alpha_G=\alpha_{G,0}\) ;
- \(x=1\) signifie \(\alpha=10\alpha_0\) ;
- \(y=-1\) signifie \(\alpha_G=\alpha_{G,0}/10\).

## Indicateurs normalises

On choisit trois largeurs de tolerance de modele-jouet :

```latex
A>0,\qquad G>0,\qquad B>0.
```

On definit la fonction :

```latex
\operatorname{clip}_{[0,1]}(z)=\min(1,\max(0,z)).
```

Indicateur atomique simplifie :

```latex
I_a(\theta)
=
\operatorname{clip}_{[0,1]}
\left(1-\frac{|x(\theta)|}{A}\right).
```

Indicateur stellaire simplifie :

```latex
I_s(\theta)
=
\operatorname{clip}_{[0,1]}
\left(1-\frac{|y(\theta)|}{G}\right).
```

Indicateur d'equilibre simplifie :

```latex
I_p(\theta)
=
\operatorname{clip}_{[0,1]}
\left(
1-\frac{\sqrt{(x(\theta)/A)^2+(y(\theta)/G)^2}}{B}
\right).
```

## Pourquoi ces indicateurs sont seulement jouets

Ces formules ne sont pas des lois physiques standard. Elles servent a creer un premier terrain de test.

Ce qu'elles capturent grossierement :

- plus \(\alpha\) s'eloigne de la valeur de reference, plus l'indicateur atomique baisse ;
- plus \(\alpha_G\) s'eloigne de la valeur de reference, plus l'indicateur stellaire baisse ;
- plus les deux s'eloignent ensemble, plus l'indicateur d'equilibre baisse.

Ce qu'elles ne capturent pas :

- la physique nucleaire detaillee ;
- la formation reelle des etoiles ;
- la chimie detaillee ;
- la formation des planetes ;
- les incertitudes physiques.

## Fonction \(F\)

```latex
F(\theta)=
(I_a(\theta),I_s(\theta),I_p(\theta)).
```

## Score \(\kappa\)

```latex
\kappa(\theta)
=
\frac{I_a(\theta)+I_s(\theta)+I_p(\theta)}{3}.
```

## Admissibilite

Pour \(\varepsilon\in[0,1]\) :

```latex
\operatorname{Adm}_\varepsilon(\omega_\theta)=1
\Longleftrightarrow
\kappa(\theta)\ge\varepsilon.
```

## Distance

Pour deux modeles :

```latex
\Delta_\Omega(\omega_{\theta_i},\omega_{\theta_j})
=
\frac{
|I_a(\theta_i)-I_a(\theta_j)|
+|I_s(\theta_i)-I_s(\theta_j)|
+|I_p(\theta_i)-I_p(\theta_j)|
}{3}.
```

## Mondres

1. On garde les modeles avec \(\kappa(\theta)\ge\varepsilon\).
2. On relie deux modeles admissibles si \(\Delta_\Omega\le\delta\).
3. Les composantes connexes du graphe obtenu sont les Mondres.

## Valeurs de depart proposees

Ces valeurs sont pedagogiques, pas definitives :

```latex
A=1,\qquad G=3,\qquad B=1.5.
```

Interpretation :

- \(A=1\) : l'indicateur atomique tombe a 0 quand \(\alpha\) varie d'un facteur 10 ;
- \(G=3\) : l'indicateur stellaire tombe a 0 quand \(\alpha_G\) varie d'un facteur 1000 ;
- \(B=1.5\) : l'indicateur d'equilibre tolere une region plus large que les deux axes pris separement.

Ces choix devront ensuite etre remplaces par des contraintes reliees explicitement a la litterature, notamment Adams 2008 et Adams 2015.

