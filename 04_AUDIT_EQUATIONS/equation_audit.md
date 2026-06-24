# Audit des équations

Ce fichier classe chaque équation selon son statut. Objectif : éviter de présenter comme preuve ce qui est seulement une définition de travail.

| Code | Équation | Statut | Vérification / remarque |
|---|---|---|---|
| E1 | `\alpha = e^2/(4\pi\varepsilon_0\hbar c)` | Formule physique standard | Définition SI de la constante de structure fine. |
| E2 | `\alpha^{-1}\approx137.035999177` | Valeur expérimentale/CODATA | À citer depuis NIST/CODATA ; valeur susceptible d’être affinée. |
| E3 | `\alpha_G = Gm_p^2/(\hbar c)` | Définition standard sans dimension | Utilisée comme constante gravitationnelle protonique dans les études d’univers alternatifs. |
| E4 | `\theta=(\alpha,\alpha_G,\mu_e,\lambda_\Lambda,Q,\eta,...)` | Définition du projet | Le choix des paramètres doit être justifié par la littérature. |
| E5 | `\Omega=\{\omega_\theta\mid\theta\in\Theta\}` | Définition | Espace de travail computationnel, pas preuve d’existence ontologique. |
| E6 | `F:\Omega\to\mathcal O` | Définition/modèle | Représente le simulateur ou modèle calculant les observables. |
| E7 | `\kappa:\Omega\to[0,1]` | Définition | Score de cohérence à construire. |
| E8 | `\Omega_\kappa^\varepsilon=\{\omega\mid\kappa(\omega)\ge\varepsilon\}` | Définition | Univers admissibles au seuil choisi. |
| E9 | `\Delta_\Omega=d_{\mathcal O}(F(\omega_i),F(\omega_j))` | Définition | Distance induite par les observables. |
| E10 | `\omega_i\sim_{\delta,\varepsilon}\omega_j` par chaînes | Définition robuste | Donne une relation d’équivalence sous conditions simples. |
| E11 | `\mathfrak M_k^{\delta,\varepsilon}=[\omega_k]` | Définition | Mondre = classe/cluster de cohérence. |
| E12 | `当_\varepsilon(\omega)=1_{\kappa(\omega)\ge\varepsilon}` | Notation symbolique définie | Équivalent académique : `Adm_\varepsilon`. |
| E13 | `手_\lambda:\Omega\to\Omega` | Notation symbolique définie | Équivalent académique : `T_\lambda`. |
| E14 | `当_\varepsilon(手_\lambda(\omega))=1` | Condition de validité | Signifie que l’intervention produit un état admissible. |
| E15 | `\mathcal M(\mathcal T)=\Gamma(\mathcal T)/\sim` | Construction issue du document Crazy Genius initial | Valable sous hypothèse \(H_0\), expérience de pensée. |

## Corrections importantes

1. Éviter d’écrire simplement \(\Lambda\) si on veut rester sans dimension. Utiliser plutôt \(\lambda_\Lambda\) ou \(\Omega_\Lambda\).
2. Ne pas dire que \(F\) est connu : c’est justement l’objet à construire.
3. Ne pas appeler les Mondres “univers parallèles” dans les documents sérieux. Dire : clusters de cohérence dans un espace paramétrique.
4. Ne pas confondre existence mathématique d’un point \(\theta\) et existence physique d’un univers réel.
