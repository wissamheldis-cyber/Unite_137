# Exemple pedagogique complet : 3 univers fictifs

Objectif : comprendre la logique generale sans physique avancee.

On imagine trois modeles d'univers :

- \(U_1=\omega_{\theta_1}\)
- \(U_2=\omega_{\theta_2}\)
- \(U_3=\omega_{\theta_3}\)

Chaque modele a trois indicateurs entre 0 et 1 :

- \(I_a\) : stabilite atomique simplifiee ;
- \(I_s\) : stabilite stellaire simplifiee ;
- \(I_p\) : plausibilite planetaire simplifiee.

## 1. Tableau des indicateurs

| Modele | \(I_a\) | \(I_s\) | \(I_p\) |
|---|---:|---:|---:|
| \(U_1\) | 0.90 | 0.80 | 0.70 |
| \(U_2\) | 0.80 | 0.75 | 0.65 |
| \(U_3\) | 0.20 | 0.25 | 0.30 |

## 2. Calcul de \(\kappa\)

On choisit :

```latex
\kappa(U)=\frac{I_a(U)+I_s(U)+I_p(U)}{3}.
```

Donc :

```latex
\kappa(U_1)=\frac{0.90+0.80+0.70}{3}=0.80.
```

```latex
\kappa(U_2)=\frac{0.80+0.75+0.65}{3}\approx0.73.
```

```latex
\kappa(U_3)=\frac{0.20+0.25+0.30}{3}=0.25.
```

On choisit un seuil :

```latex
\varepsilon=0.60.
```

Alors :

- \(U_1\) est admissible car \(0.80\ge0.60\) ;
- \(U_2\) est admissible car \(0.73\ge0.60\) ;
- \(U_3\) n'est pas admissible car \(0.25<0.60\).

## 3. Calcul d'une distance simple

On choisit :

```latex
d_{\mathcal O}(U,V)
=
\frac{|I_a(U)-I_a(V)|+|I_s(U)-I_s(V)|+|I_p(U)-I_p(V)|}{3}.
```

Distance entre \(U_1\) et \(U_2\) :

```latex
d_{\mathcal O}(U_1,U_2)
=
\frac{|0.90-0.80|+|0.80-0.75|+|0.70-0.65|}{3}
=
\frac{0.10+0.05+0.05}{3}
\approx0.067.
```

Distance entre \(U_1\) et \(U_3\) :

```latex
d_{\mathcal O}(U_1,U_3)
=
\frac{0.70+0.55+0.40}{3}
=0.55.
```

Distance entre \(U_2\) et \(U_3\) :

```latex
d_{\mathcal O}(U_2,U_3)
=
\frac{0.60+0.50+0.35}{3}
\approx0.483.
```

## 4. Mini-cluster

On choisit :

```latex
\delta=0.10.
```

Deux modeles admissibles sont relies si leur distance est inferieure ou egale a \(0.10\).

- \(U_1\) et \(U_2\) sont admissibles et proches : \(0.067\le0.10\).
- \(U_3\) n'est pas admissible, donc il ne peut pas appartenir a un Mondre pour \(\varepsilon=0.60\).

Le mini-cluster obtenu est :

```latex
\mathfrak M_1^{0.10,0.60}=\{U_1,U_2\}.
```

## 5. Idee a retenir

Un Mondre n'est pas un univers.  
Un Mondre est un groupe de modeles admissibles et relies par petites distances.

