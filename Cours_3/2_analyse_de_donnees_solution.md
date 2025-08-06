---
jupytext:
  text_representation:
    extension: .md
    format_name: myst
    format_version: 0.13
    jupytext_version: 1.16.7
kernelspec:
  display_name: Python 3 (ipykernel)
  language: python
  name: python3
---

+++ {"nbgrader": {"grade": false, "grade_id": "cell-3876f910a24fe8a7", "locked": true, "schema_version": 3, "solution": false}}

# VI-ME-RÉ-BAR sur des données «réelles»

+++ {"nbgrader": {"grade": false, "grade_id": "cell-8647bce9e2a5d173", "locked": true, "schema_version": 3, "solution": false}}

Aujourd'hui nous allons analyser un jeu de données qui comporte des
images de pommes et de bananes avec comme objectif de *classer
automatiquement* les images de pommes versus celles de bananes.

+++ {"nbgrader": {"grade": false, "grade_id": "cell-8647bce9e2a5d174", "locked": true, "schema_version": 3, "solution": false}}

## Import des bibliothèques et utilitaires

```{code-cell} ipython3
---
nbgrader:
  grade: false
  grade_id: cell-106177762ff8d9b5
  locked: true
  schema_version: 3
  solution: false
  task: false
---
# Rechargement automatique
%load_ext autoreload
%autoreload 2
# Import des utilitaires
from intro_science_donnees import *
from utilities import *
# Configuration intégration dans Jupyter
%matplotlib widget
```

+++ {"nbgrader": {"grade": false, "grade_id": "cell-11d255d13abd4972", "locked": true, "schema_version": 3, "solution": false, "task": false}}

## Étape 0: chargement du jeu de données

+++ {"nbgrader": {"grade": false, "grade_id": "cell-11d255d13abd4973", "locked": true, "schema_version": 3, "solution": false, "task": false}}

:::{admonition} Exercice
En vous inspirant de la [feuille de bonnes
pratiques](1_bonnes_pratiques.md), chargez les images du jeu de
données 'ApplesAndBananasSimple', dans la variable `images`, et
affichez les.
:::

```{code-cell} ipython3
---
nbgrader:
  grade: false
  grade_id: cell-a7eef074d0ac872f
  locked: false
  schema_version: 3
  solution: true
  task: false
---
### BEGIN SOLUTION
from intro_science_donnees import *
dataset_dir = os.path.join(data.dir, 'ApplesAndBananasSimple')
images = load_images(dataset_dir, "*.png")
image_grid(images, titles=images.index)
### END SOLUTION)
```

+++ {"nbgrader": {"grade": false, "grade_id": "cell-d7d7ff6550223d3e", "locked": true, "schema_version": 3, "solution": false, "task": false}}

## Étape 1: prétraitement et [VI]sualisation

+++ {"nbgrader": {"grade": false, "grade_id": "cell-eb2909432b6312ab", "locked": true, "schema_version": 3, "solution": false, "task": false}}

Observez les images en détails. Êtes vous capable de différencier les
pommes des bananes ? Essayez d'imaginer comment votre cerveau réussi
un tel exercice !

+++ {"nbgrader": {"grade": false, "grade_id": "cell-1ad9ea64fc9cfd94", "locked": true, "schema_version": 3, "solution": false, "task": false}}

### Prétraitement

Les données sont très souvent prétraitées c'est-à-dire **résumées
selon différentes caractéristiques** : chaque élément du jeu de
données est décrit par un ensemble
d'[**attributs**](https://en.wikipedia.org/wiki/Feature_(machine_learning))
-- propriétés ou caractéristiques mesurables de cet élément ; pour un
animal, cela peut être sa taille, sa température corporelle, etc.

C'est également le cas dans notre jeu de données : une image est
décrite par la couleur de chacun de ses pixels. Cependant les pixels
sont trop nombreux pour nos besoins. Nous voulons à la place juste
quelques attributs résumant les propriétés du fruit dans l'image,
comme sa couleur ou sa forme moyenne: ce sont les données
prétraitées. Nous verrons la semaine prochaine comment **extraire ces
attributs** depuis les images.

Pour ce TP, une table contenant les données prétraitées vous est
fournie dans le fichier `attributs.csv` qu'il suffit donc de charger:

```{code-cell} ipython3
---
nbgrader:
  grade: false
  grade_id: cell-a322f1aa4ab94e73
  locked: true
  schema_version: 3
  solution: false
  task: false
---
df = pd.read_csv("attributs.csv", index_col=0)
df
```

+++ {"nbgrader": {"grade": false, "grade_id": "cell-045dcd312be9ba57", "locked": true, "schema_version": 3, "solution": false, "task": false}}

Cette table de données contient en colonne les attributs (*features*)
de nos images ainsi que leurs classes (*vérité terrain*, *ground
truth*): 1 si c'est une image de pomme et -1 si c'est une banane.

+++ {"nbgrader": {"grade": false, "grade_id": "cell-aa604d5354811a16", "locked": true, "schema_version": 3, "solution": false, "task": false}}

:::{note}

Cette table est tout ce dont nous aurons besoin dans la suite. 
    
:::

+++ {"nbgrader": {"grade": false, "grade_id": "cell-85e26887a30112ac", "locked": true, "schema_version": 3, "solution": false, "task": false}}

### Visualisation

**Exercice:** Tout d'abord, extrayez quelques statistiques simples et
observez votre table avec la méthode `describe`:

```{code-cell} ipython3
---
nbgrader:
  grade: false
  grade_id: cell-fb6f78878deb1b59
  locked: false
  schema_version: 3
  solution: true
  task: false
---
### BEGIN SOLUTION
df.describe()
### END SOLUTION
```

+++ {"nbgrader": {"grade": false, "grade_id": "cell-d7facf4fac2c600c", "locked": true, "schema_version": 3, "solution": false, "task": false}}

Nous pouvons visualiser cette table sous forme de carte de chaleur
(*heat map*) aisément:

```{code-cell} ipython3
---
nbgrader:
  grade: false
  grade_id: cell-59b086b9a7351acb
  locked: true
  schema_version: 3
  solution: false
  task: false
---
df.style.background_gradient(cmap='coolwarm')
```

+++ {"nbgrader": {"grade": false, "grade_id": "cell-6cc172376a6a1121", "locked": true, "schema_version": 3, "solution": false, "task": false}}

La carte de chaleur est appliquée à chaque colonne
indépendamment. Ainsi, nous visualisons la variation de chaque colonne
même si les valeurs sont dans des unités différentes ou avec des
ordres de grandeur différents, comme c'est le cas ici.

+++ {"nbgrader": {"grade": false, "grade_id": "cell-193e638c102d8d62", "locked": true, "schema_version": 3, "solution": false, "task": false}}

La prochaine étape est de calculer la corrélation entre les colonnes;
comme vu en cours, ces corrélations ne sont pas représentatives quand
les colonnes n'ont pas le même ordre de grandeur. Nous devons donc
**standardiser** chaque colonne de sorte à avoir la moyenne à $0$ et
l'écart-type à $1$.

+++ {"nbgrader": {"grade": false, "grade_id": "cell-fefe4d124f205c7d", "locked": true, "schema_version": 3, "solution": false, "task": false}}

:::{admonition} Exercice

Standardisez la table : colonne par colonne, soustrayez la moyenne
puis divisez par l'écart-type; affectez le résultat à `dfstd`. Comme
la semaine dernière, pas besoin de boucle: utilisez la vectorisation!

:::

```{code-cell} ipython3
---
nbgrader:
  grade: false
  grade_id: cell-0c29581ba1da5a27
  locked: false
  schema_version: 3
  solution: true
  task: false
---
### BEGIN SOLUTION
dfstd =  (df - df.mean()) / df.std()
dfstd
### END SOLUTION
```

+++ {"nbgrader": {"grade": false, "grade_id": "cell-26178c2d52dee7fb", "locked": true, "schema_version": 3, "solution": false, "task": false}}

Vérifiez que cette nouvelle table est effectivement standarisée à
l'aide des commandes suivantes (vérifiez que la moyenne est à 0 et
l'écart type à 1):

```{code-cell} ipython3
---
nbgrader:
  grade: false
  grade_id: cell-5a37f3af26472421
  locked: true
  schema_version: 3
  solution: false
  task: false
---
dfstd.describe()
```

```{code-cell} ipython3
---
nbgrader:
  grade: true
  grade_id: cell-1334dd39d25778b2
  locked: true
  points: 2
  schema_version: 3
  solution: false
  task: false
---
assert dfstd.shape == df.shape
assert dfstd.index.equals(df.index)
assert dfstd.columns.equals(df.columns)
assert (abs(dfstd.mean()) < 0.01).all()
assert (abs(dfstd.std() - 1) < 0.1).all()
```

+++ {"nbgrader": {"grade": false, "grade_id": "cell-d53234dfccf90ba6", "locked": true, "schema_version": 3, "solution": false, "task": false}}

Mince, ce n'est pas exactement ce qu'on veut ! La valeur du fruit
correspond à une **étiquette** et pas à une **valeur**; on veut donc
garder les valeurs originelles -1 pour les bananes et 1 pour les
pommes.

Pour cela, le plus simple est de réaffecter la colonne d'origine:

```{code-cell} ipython3
---
nbgrader:
  grade: false
  grade_id: cell-05f8cc17ab9a5c02
  locked: true
  schema_version: 3
  solution: false
  task: false
---
dfstd['class'] = df['class']
dfstd
```

+++ {"nbgrader": {"grade": false, "grade_id": "cell-42a3abe8791a4315", "locked": true, "schema_version": 3, "solution": false, "task": false}}

### Observations

+++ {"nbgrader": {"grade": false, "grade_id": "cell-63ce671dbea4f35c", "locked": true, "schema_version": 3, "solution": false, "task": false}}

:::{admonition} Exercice
Regardez la carte de chaleur de la table standarisée;
elle devrait être identique à la précédente.
:::

```{code-cell} ipython3
---
nbgrader:
  grade: false
  grade_id: cell-ce7b2effecfa8a5d
  locked: false
  schema_version: 3
  solution: true
  task: false
---
### BEGIN SOLUTION
dfstd.style.background_gradient(cmap='coolwarm')
### END SOLUTION
```

+++ {"nbgrader": {"grade": false, "grade_id": "cell-e5f384409c2d18ab", "locked": true, "schema_version": 3, "solution": false, "task": false}}

:::{admonition} Exercice

1.  Produisez une carte de chaleur de la matrice de corrélation.

    **Indication:** si nécessaire, consultez le cours 2.
:::

```{code-cell} ipython3
---
nbgrader:
  grade: false
  grade_id: cell-5d6f2f8188882c92
  locked: false
  schema_version: 3
  solution: true
  task: false
---
### BEGIN SOLUTION
dfstd.corr().style.background_gradient(cmap ='coolwarm', axis=None)
### END SOLUTION
```

+++ {"nbgrader": {"grade": true, "grade_id": "cell-42ea408841ec0159", "locked": false, "points": 0, "schema_version": 3, "solution": true, "task": false}}

:::{admonition}

2.  Quel(s) attribut(s) est (sont) correlé(s) au type de fruit ?
    Pouvez vous indiquer quel type de fruit est le «plus» rouge et lequel est
    le «plus» allongé ? Y a-t-il des exceptions ?
    
    BEGIN SOLUTION
    
    L'élongation est fortement corrélée (négativement) avec le type de
    fruit, les bananes étant, en moyenne, plus allongées que les
    pommes.
    
    La couleur est faiblement corrélée avec le type de fruit, les
    pommes tendant légèrement à être plus rouges que les bananes.
    
    END SOLUTION

:::

+++ {"nbgrader": {"grade": false, "grade_id": "cell-30a2ce5f1e7c564b", "locked": true, "schema_version": 3, "solution": false, "task": false}}

Il existe quelques valeurs aberrantes (*outliers*), comme, par exemple
deux bananes rouges; on peut les identifier à l'aide d'une
visualisation en nuage de points (*scatter plot*), où chaque image est
positionnée en fonction des valeurs de ses attributs:

```{code-cell} ipython3
---
nbgrader:
  grade: false
  grade_id: cell-3a943ea0d8fd622f
  locked: true
  schema_version: 3
  solution: false
  task: false
---
make_scatter_plot(dfstd, images, axis='square')
```

+++ {"nbgrader": {"grade": false, "grade_id": "cell-4be4c177b85c9ea7", "locked": true, "schema_version": 3, "solution": false, "task": false}}

On peut aussi visualiser le jeu de données à l'aide d'un pair plot. 

:::{admonition} Exercice

En vous inspirant du cours de la semaine dernière, utilisez `Seaborn`
pour produire un pair plot comparant la rougeur et l'élongation des
fruits, en représentant chaque classe par une couleur (option
`hue`). Utilisez l'option `palette` pour choisir `Set2` comme palette
de couleurs et l'option `diag_kind` pour choisir une représentation en
histogrammes sur la diagonale.

:::

```{code-cell} ipython3
---
nbgrader:
  grade: false
  grade_id: cell-bd856139dbfc04d8
  locked: false
  schema_version: 3
  solution: true
  task: false
---
### BEGIN SOLUTION
import seaborn as sns
sns.pairplot(dfstd, hue="class", diag_kind="hist", palette='Set2');
### END SOLUTION
```

+++ {"nbgrader": {"grade": false, "grade_id": "cell-ea1ae3bf85efb5ac", "locked": true, "schema_version": 3, "solution": false, "task": false}}

:::{attention} Remarque importante
Un seul attribut (la rougeur ou
l'élongation) est presque suffisant pour parfaitement séparer les
pommes des bananes.
:::

+++ {"heading_collapsed": true, "nbgrader": {"grade": false, "grade_id": "cell-61f22f6356336879", "locked": true, "schema_version": 3, "solution": false, "task": false}}

## Étape 2: [ME]sure de performance (*[ME]tric*)

+++ {"hidden": true, "nbgrader": {"grade": false, "grade_id": "cell-61f22f635633687a", "locked": true, "schema_version": 3, "solution": false, "task": false}}

Mesurer les performances de ce problème de classification revient à
déterminer notre capacité à séparer les pommes des bananes (un
problème de classification).

+++ {"hidden": true, "nbgrader": {"grade": false, "grade_id": "cell-566038093ef58836", "locked": true, "schema_version": 3, "solution": false, "task": false}}

### Partition (*split*) du jeu de données en ensemble d'entraînement (*training set*) et ensemble de test (*test set*)

+++ {"hidden": true, "nbgrader": {"grade": false, "grade_id": "cell-858740fbee6099c6", "locked": true, "schema_version": 3, "solution": false, "task": false}}

Séparons d'abord les colonnes de notre table selon:

- `X`: les attributs permettant d'effectuer des prédictions
- `Y`: la *vérité terrain*: ce que l'on veut prédire; ici le type de
  fruit. Pour cela on définit:

```{code-cell} ipython3
---
hidden: true
nbgrader:
  grade: false
  grade_id: cell-a032a5bd3cee8e8f
  locked: true
  schema_version: 3
  solution: false
  task: false
---
X = dfstd[['redness', 'elongation']]
Y = dfstd['class']
```

+++ {"hidden": true, "nbgrader": {"grade": false, "grade_id": "cell-4ca41aad6aeac76f", "locked": true, "schema_version": 3, "solution": false, "task": false}}

:::{hint} Pourquoi cette notation $X$ et $Y$ ?

Car on essaye de définir un
*modèle prédictif* $f$; pour chaque élément d'index $i$, on veut
prédire la vérité terrain $Y_i$ à partir de la valeur $X_i$ des
attributs. Idéalement on aurait $Y_i = f(X_i)$, pour tout $i$.

:::

+++ {"hidden": true, "nbgrader": {"grade": false, "grade_id": "cell-240a7fb7e963b11d", "locked": true, "schema_version": 3, "solution": false, "task": false}}

Nous allons maintenant partitionner nos images en un **ensemble
d'entraînement** et un **ensemble de test**.

- L'ensemble d'entraînement servira à **entraîner notre modèle
  prédictif $f$**, c'est-à-dire à ajuster ses paramètres pour qu'il
  colle au mieux aux données de cet ensemble.
  
- L'ensemble de test servira à mesurer la performance de ce modèle
  prédictif.
  
Comme notre problème est de petite taille, on va partitionner les
images en deux ensembles de même taille.

L'utilitaire `split_data` fourni dans `utilities.py` partitionne
aléatoirement l'index des lignes de `X` et `Y` en deux ensembles de
même taille:

```{code-cell} ipython3
---
hidden: true
nbgrader:
  grade: false
  grade_id: cell-6cf3f376975cea19
  locked: true
  schema_version: 3
  solution: false
  task: false
---
train_index, test_index = split_data(X, Y, seed=0)
train_index, test_index
```

+++ {"hidden": true, "nbgrader": {"grade": false, "grade_id": "cell-0a0f464a80d9b33d", "locked": true, "schema_version": 3, "solution": false, "task": false}}

Séparons en conséquence la table des attributs `X`:

```{code-cell} ipython3
---
hidden: true
nbgrader:
  grade: false
  grade_id: cell-6cf3f376975cea20
  locked: true
  schema_version: 3
  solution: false
  task: false
---
Xtrain = X.iloc[train_index]
Xtest = X.iloc[test_index]
```

+++ {"hidden": true, "nbgrader": {"grade": false, "grade_id": "cell-844a1e6707830d05", "locked": true, "schema_version": 3, "solution": false, "task": false}}

:::{admonition} Exercice
Faites de même pour les étiquettes.
:::

```{code-cell} ipython3
---
hidden: true
nbgrader:
  grade: false
  grade_id: cell-07ca6f0475d513c9
  locked: false
  schema_version: 3
  solution: true
  task: false
---
### BEGIN SOLUTION
Ytrain = Y.iloc[train_index]
Ytest = Y.iloc[test_index]
### END SOLUTION
```

```{code-cell} ipython3
---
hidden: true
nbgrader:
  grade: true
  grade_id: cell-55cbfd3b374091b5
  locked: true
  points: 2
  schema_version: 3
  solution: false
  task: false
---
assert Ytest.shape == Ytrain.shape
assert pd.concat([Ytest, Ytrain]).sort_index().equals(Y.sort_index())
assert Ytest.value_counts().sort_index().equals(Ytrain.value_counts().sort_index())
```

+++ {"hidden": true, "nbgrader": {"grade": false, "grade_id": "cell-87cb8544862cfb9d", "locked": true, "schema_version": 3, "solution": false, "task": false}}

On peut maintenant regarder les images qui serviront à entraîner notre
modèle prédictif.

```{code-cell} ipython3
---
hidden: true
nbgrader:
  grade: false
  grade_id: cell-e237d501cc19902f
  locked: true
  schema_version: 3
  solution: false
  task: false
---
image_grid(images.iloc[train_index], titles=train_index)
```

+++ {"hidden": true, "nbgrader": {"grade": false, "grade_id": "cell-631da63da34faca9", "locked": true, "schema_version": 3, "solution": false, "task": false}}

:::{admonition} Exercice
Faites de même avec les images de test.
:::

```{code-cell} ipython3
---
hidden: true
nbgrader:
  grade: false
  grade_id: cell-61df66254e2ef13e
  locked: false
  schema_version: 3
  solution: true
  task: false
---
### BEGIN SOLUTION
image_grid(images.iloc[test_index], titles=test_index)
### END SOLUTION
```

+++ {"hidden": true, "nbgrader": {"grade": false, "grade_id": "cell-63bc0f2a545e795e", "locked": true, "schema_version": 3, "solution": false, "task": false}}

:::{hint} Remarque

L'ensemble d'entraînement et l'ensemble de test contiennent
la même proportion de pommes et de bananes que le jeu de données
initial. L'utilitaire `split_data`a été conçu pour le garantir!

:::

+++ {"hidden": true, "nbgrader": {"grade": false, "grade_id": "cell-284c022c7df9157d", "locked": true, "schema_version": 3, "solution": false, "task": false}}

L'utilitaire `make_scatter_plot` fourni permet aussi de visualiser les
ensembles d'entrainement et de test comme des nuages de points, en
représentant chaque donnée d'entraînement par l'image associée et
chaque donnée de test un point d'interrogation car sa classe
(pomme/banane) est cachée.

```{code-cell} ipython3
---
hidden: true
nbgrader:
  grade: false
  grade_id: cell-42fd5d0a9afe5e4d
  locked: true
  schema_version: 3
  solution: false
  task: false
---
make_scatter_plot(dfstd, images, train_index, test_index, axis='square')
```

+++ {"hidden": true, "nbgrader": {"grade": false, "grade_id": "cell-afad01634691448a", "locked": true, "schema_version": 3, "solution": false, "task": false}}

### Calcul du taux d'erreur

On suppose que l'on a :

- Un vecteur `solutions` contenant les valeurs cibles (les "vraies"
  classes : 1 pour les pommes et -1 pour les bananes).
- Un vecteur `prédictions` contenant des valeur prédites (les classes
  estimées).

Le *taux d'erreur* (*error rate*) est défini comme la fraction $\frac
e n$, où $e$ est le nombre de prédictions incorrectes et $n$ le nombre
total de prédictions. C'est une mesure de performance les prédictions.

+++ {"hidden": true, "nbgrader": {"grade": false, "grade_id": "cell-092a1faf3f2aba58", "locked": true, "schema_version": 3, "solution": false, "task": false}}

:::{admonition} Exercice
1.  Déterminer à la main $e$, $n$ et le taux d'erreur pour l'exemple
    suivant :
:::

```{code-cell} ipython3
---
hidden: true
nbgrader:
  grade: false
  grade_id: cell-d6e62d9e27ea3fb9
  locked: true
  schema_version: 3
  solution: false
  task: false
---
solutions = pd.Series([1, 1, -1, 1, 1])
predictions = pd.Series([1, -1, 1, 1, 1])
```

+++ {"hidden": true, "nbgrader": {"grade": true, "grade_id": "cell-6adb2830391869f3", "locked": false, "points": 0, "schema_version": 3, "solution": true, "task": false}}

BEGIN SOLUTION

$e = 2$, $n=5$, $\frac{e}{n}= \frac{2}{5} = 0.4$

END SOLUTION

+++ {"hidden": true, "nbgrader": {"grade": false, "grade_id": "cell-19a51f97d9c9e63d", "locked": true, "schema_version": 3, "solution": false, "task": false}}

:::{admonition}
2.  Calculez le même taux d'erreur avec Python  
    **Défi :** cela peut se faire en une petite ligne 😉
:::

```{code-cell} ipython3
---
hidden: true
nbgrader:
  grade: false
  grade_id: cell-cc44cd5916755f56
  locked: false
  schema_version: 3
  solution: true
  task: false
---
### BEGIN SOLUTION
(predictions != solutions).mean()
### END SOLUTION
```

+++ {"hidden": true, "nbgrader": {"grade": false, "grade_id": "cell-afad01634691448b", "locked": true, "schema_version": 3, "solution": false, "task": false}}

:::{admonition}
3.  Ouvrez le fichier <a href="utilities.py">utilities.py</a>, et
    complétez le code de la fonction `error_rate` en
    généralisant votre calcul précédent.

4.  Vérifiez votre fonction sur l'exemple ci-dessus
:::

```{code-cell} ipython3
---
hidden: true
nbgrader:
  grade: false
  grade_id: cell-a4706e9d08b0a817
  locked: false
  schema_version: 3
  solution: true
  task: false
---
### BEGIN SOLUTION
error_rate(solutions, predictions)
### END SOLUTION
```

+++ {"hidden": true, "nbgrader": {"grade": true, "grade_id": "cell-7ffc7bbe9657debe", "locked": false, "points": 0, "schema_version": 3, "solution": true, "task": false}}

:::{admonition}
5.  Écrivez des tests (avec `assert`) qui vérifient que :

    - le taux d'erreur entre `solution=Ytrain` et `prediction=Ytrain`
      est nul (pourquoi ?)

      BEGIN SOLUTION

      Il n'y a aucune erreur de prédiction: $e=0$.

      END SOLUTION

    - le taux d'erreur entre `solution=Ytrain` et
      `prediction=[1,...,1]` est de 0,5 (pourquoi ?)

      BEGIN SOLUTION

      La prédiction est erronnée chaque fois que `Ytrain[i]` vaut $-1$, soit une fois sur deux.

      END SOLUTION

    - le taux d'erreur entre `solution=Ytrain` et
      `prediction=[0,...,0]` est de un (pourquoi ?)

      BEGIN SOLUTION

      La prédiction $0$ est toujours erronnée car `Ytrain[i]` vaut soit $-1$, soit $-1$.

      END SOLUTION

    :::{tip} Astuce
    Vous pouvez utiliser `np.zeros(Ytrain.shape)` pour
    générer un tableau `[0,...,0]` de même taille que `Ytrain`, et de
    même `np.ones(Ytrain.shape)` pour `[1,. ..,1]`.
    :::
:::

```{code-cell} ipython3
---
hidden: true
nbgrader:
  grade: false
  grade_id: cell-f10f63342860aa0d
  locked: false
  schema_version: 3
  solution: true
  task: false
---
### BEGIN SOLUTION
assert error_rate(Ytrain, Ytrain) == 0
assert error_rate(Ytrain, np.ones(Ytrain.shape)) == 0.5
assert error_rate(Ytrain, np.zeros(Ytrain.shape)) == 1
### END SOLUTION
```

+++ {"hidden": true, "nbgrader": {"grade": false, "grade_id": "cell-16fd7e648da0d5f0", "locked": true, "schema_version": 3, "solution": false, "task": false}}

La bibliothèque d'apprentissage statistique
[`scikit-learn`](https://en.wikipedia.org/wiki/Scikit-learn) également
appelée `sklearn` a une fonction `accuracy_score` qui calcule la
précision des prédictions. Ainsi, et comme vérification
supplémentaire, nous pouvons tester que
`error_rate + accuracy_score = 1` en utilisant les mêmes exemples que
ci-dessus.

```{code-cell} ipython3
---
hidden: true
nbgrader:
  grade: true
  grade_id: cell-f4c4c09dd8d3eed8
  locked: true
  points: 2
  schema_version: 3
  solution: false
  task: false
---
from sklearn.metrics import accuracy_score
assert abs(error_rate(Ytrain, Ytrain)                 + accuracy_score(Ytrain, Ytrain)                 - 1) <= .1
assert abs(error_rate(Ytrain, np.zeros(Ytrain.shape)) + accuracy_score(Ytrain, np.zeros(Ytrain.shape)) - 1) <= .1
assert abs(error_rate(Ytrain, np.ones(Ytrain.shape))  + accuracy_score(Ytrain, np.ones (Ytrain.shape)) - 1) <= .1
```

+++ {"heading_collapsed": true, "nbgrader": {"grade": false, "grade_id": "cell-429fc2516bb30344", "locked": true, "schema_version": 3, "solution": false, "task": false}}

## Étape 3: [RÉ]férence (*base line*)

+++ {"hidden": true, "nbgrader": {"grade": false, "grade_id": "cell-1db4578e47bf6caf", "locked": true, "schema_version": 3, "solution": false, "task": false}}

### Mon premier classificateur : plus proche voisin

Le classificateur du **plus proche voisin** est une méthode très
simple: pour classer une entrée non étiquetée, nous cherchons l'entrée
étiquettée la plus proche et prenons son étiquette. Vous pourrez
facilement le mettre en oeuvre plus tard dans le semestre en fin de
projet 1.

Pour le moment nous allons utiliser `scikit-learn` qui implante un
classificateur plus général appelé **$k$-plus proches voisins** (KNN:
*$k$-Nearest Neighbors*). Avec ce classificateur, une entrée non
étiquetée est classée en fonction des étiquettes de ses $k$ plus
proches voisins. L'entrée sera prédite comme appartenant à la classe C
si la majorité de ces $k$ plus proches voisins appartient à la classe
C. Le classificateur du plus proche voisin correspond au cas
particulier $k=1$.

+++ {"hidden": true, "nbgrader": {"grade": false, "grade_id": "cell-2317616397cfc6da", "locked": true, "schema_version": 3, "solution": false, "task": false}}

:::{admonition} Exercice
1.  Importez le classificateur `KNeighborsClassifier` à partir de
    `sklearn.neighbors`. Utilisez-le pour construire un nouveau
    modèle, en fixant le nombre de voisins à un (voir le
    [CM3](CM3.md)). Appelez-le `classifier`.
2.  Entraînez ce modèle avec `Xtrain` en appelant la méthode "fit".
3.  Utilisez ensuite le modèle formé pour créer deux vecteurs de
    prédiction `Ytrain_predicted` et `Ytest_predicted` en appelant le
    méthode `predict`.
4.  Calculez `e_tr`, le taux d'erreur de l'entrainement et `e_te` le
    taux d'erreur des tests.

**Indication** : consultez le cours et la documentation aussi souvent
que nécessaire, en commençant par taper `KNeighborsClassifier?`
:::
<!-- WARNING: `scikit-learn` uses lists for prediction labels instead
of column vectors. You will have to replace `Ytrain` by
`Ytrain.ravel()` and `Ytest` by `Ytest.ravel()` to avoid an error
message and wrong error rates.-->

```{code-cell} ipython3
---
hidden: true
nbgrader:
  grade: false
  grade_id: cell-85205b5012588319
  locked: false
  schema_version: 3
  solution: true
  task: false
---
### BEGIN SOLUTION
from sklearn.neighbors import KNeighborsClassifier
classifier = KNeighborsClassifier(n_neighbors=1)
classifier.fit(Xtrain, Ytrain) 
Ytrain_predicted = classifier.predict(Xtrain)
Ytest_predicted = classifier.predict(Xtest)
e_tr = error_rate(Ytrain, Ytrain_predicted)
e_te = error_rate(Ytest, Ytest_predicted)
### END SOLUTION
print("NEAREST NEIGHBOR CLASSIFIER")
print("Training error:", e_tr)
print("Test error:", e_te)
```

+++ {"hidden": true, "nbgrader": {"grade": false, "grade_id": "cell-026c9eceb600f5f6", "locked": true, "schema_version": 3, "solution": false, "task": false}}

Ce problème est simple: nous n'avons aucune erreur dans l'ensemble
d'entraînement et deux erreurs dans l'ensemble de test.

+++ {"hidden": true, "nbgrader": {"grade": false, "grade_id": "cell-b479722a4484a04a", "locked": true, "schema_version": 3, "solution": false, "task": false}}

### Ensuite, nous superposons les prédictions faites sur l'ensemble de test sur un nuage de points ...

```{code-cell} ipython3
---
hidden: true
nbgrader:
  grade: false
  grade_id: cell-fdaa23f990c0b172
  locked: true
  schema_version: 3
  solution: false
  task: false
---
# The training examples are shown as white circles and the test examples are black squares.
# The predictions made are shown as letters in the black squares.
make_scatter_plot(X, images,
                  train_index, test_index, 
                  predicted_labels=Ytest_predicted, axis='square')
```

+++ {"hidden": true, "nbgrader": {"grade": true, "grade_id": "cell-675f918294af4213", "locked": false, "points": 0, "schema_version": 3, "solution": true, "task": false}}

:::{admonition} Exercice
Observez la figure. Qui y a-t-il selon l'axe des x et des y?
Rédigez la réponse.
:::

BEGIN SOLUTION

- en x: la rougeur du fruit (*redness*)
- en y: l'élongation du fruit (*elongation*)

END SOLUTION

+++ {"hidden": true, "nbgrader": {"grade": false, "grade_id": "cell-a11a418d2b25ea3e", "locked": true, "schema_version": 3, "solution": false, "task": false}}

### ... ensuite, nous montrons la "vérité terrain" et calculons le taux d'erreur

```{code-cell} ipython3
---
hidden: true
nbgrader:
  grade: false
  grade_id: cell-2dd6ec8b3c3c3005
  locked: true
  schema_version: 3
  solution: false
  task: false
---
# The training examples are shown as white circles and the test examples are blue squares.
make_scatter_plot(X, images.apply(transparent_background_filter),
                  train_index, test_index, 
                  predicted_labels='GroundTruth', axis='square')
```

+++ {"heading_collapsed": true, "nbgrader": {"grade": false, "grade_id": "cell-d9cb6b44a99ec6d2", "locked": true, "schema_version": 3, "solution": false, "task": false}}

## Étape 4: [BAR]res d'erreur (*error bar*)

+++ {"hidden": true, "nbgrader": {"grade": false, "grade_id": "cell-d9cb6b44a99ec6d3", "locked": true, "schema_version": 3, "solution": false, "task": false}}

Une fois les résultats obtenus nous devons évaluer leur
significativité en calculant les barres d'erreurs. Évidemment, comme
nous n'avons que dix exemples de test, on ne peut observer plus que
dix erreurs; dans l'absolu ce n'est pas énorme mais pour notre exemple
ça le serait!

+++ {"hidden": true, "nbgrader": {"grade": false, "grade_id": "cell-d9cb6b44a99ec6d4", "locked": true, "schema_version": 3, "solution": false, "task": false}}

### Barre d'erreur 1-sigma

:::{admonition} Exercice
Déterminez une première estimation de la barre d'erreur
en calculant l'erreur standard $\sigma$ sur l'ensemble
d'entrainement. Pour rappel, $\sigma = \sqrt{\frac{e_{te} *
(1-e_{te})}{n}}$ où $e_{te}$ est le taux d'erreur et $n$ est le nombre
de tests effectués.

De combien d'exemples aurions nous eu besoin pour diviser cette barre
d'erreur par un facteur de deux?
:::

```{code-cell} ipython3
---
hidden: true
nbgrader:
  grade: false
  grade_id: cell-f68b51ca08347f6b
  locked: false
  schema_version: 3
  solution: true
  task: false
---
### BEGIN SOLUTION
n_te = len(Ytest)
sigma = np.sqrt(e_te * (1-e_te) / n_te)
### END SOLUTION
print(f"TEST SET ERROR RATE: {e_te:.2f}")
print(f"TEST SET STANDARD ERROR: {sigma:.2f}")
```

```{code-cell} ipython3
---
hidden: true
nbgrader:
  grade: true
  grade_id: cell-c96fd570127e77c3
  locked: true
  points: 2
  schema_version: 3
  solution: false
  task: false
---
assert abs( sigma - 0.13 ) < 0.1
```

+++ {"hidden": true, "nbgrader": {"grade": false, "grade_id": "cell-209765e9c10f8f32", "locked": true, "schema_version": 3, "solution": false, "task": false}}

### Barre d'erreur par validation croisée (*cross-validation*)

Calculons maintenant une autre estimation de la barre d'erreur en
répétant l'évaluation de performance pour de multiples partitions
entre ensemble d'entraînement et ensemble de test. Pour cela on peut
répéter 100 fois la partition du jeu de données en ensemble
d'entraînement et de test et calculer la moyenne et l'écart-type de
l'erreur standard de ces réplicats. En un sens, ce résultat est plus
informatif puisque il prend en compte la variabilité de l'ensemble
d'entraînement et de test.

:::{admonition} Remarque
Cette estimation reste cependant biaisée; mais cela est
hors programme.
:::

```{code-cell} ipython3
---
hidden: true
nbgrader:
  grade: false
  grade_id: cell-92de02e0f28233e9
  locked: true
  schema_version: 3
  solution: false
  task: false
---
n_te = 10
SSS = StratifiedShuffleSplit(n_splits=n_te, test_size=0.5, random_state=5)
E = np.zeros([n_te, 1])
k = 0
for train_index, test_index in SSS.split(X, Y):
    print("TRAIN:", train_index, "TEST:", test_index)
    Xtrain, Xtest = X.iloc[train_index], X.iloc[test_index]
    Ytrain, Ytest = Y.iloc[train_index], Y.iloc[test_index]
    classifier.fit(Xtrain, Ytrain.ravel()) 
    Ytrain_predicted = classifier.predict(Xtrain)
    Ytest_predicted = classifier.predict(Xtest)
    e_te = error_rate(Ytest, Ytest_predicted)
    print("TEST ERROR RATE:", e_te)
    E[k] = e_te
    k = k + 1
    
e_te_ave = np.mean(E)
# It is bad practice to show too many decimal digits:
print(f"\n\nCV ERROR RATE: {e_te_ave:.2f}")
print(f"CV STANDARD DEVIATION: {np.std(E):.2f}")

sigma = np.sqrt(e_te_ave * (1-e_te_ave) / n_te)
print(f"TEST SET STANDARD ERROR (for comparison): {sigma:.2f}")
```

+++ {"heading_collapsed": true, "nbgrader": {"grade": false, "grade_id": "cell-f2330dcf5f3ebc8c", "locked": true, "schema_version": 3, "solution": false, "task": false}}

## Conclusion

+++ {"hidden": true, "nbgrader": {"grade": false, "grade_id": "cell-f2330dcf5f3ebc8e", "locked": true, "schema_version": 3, "solution": false, "task": false}}

:::{admonition}

C'est la fin de notre première classification d'images par apprentissage
statistique. Nous avons appliqué le schéma VI-ME-RÉ-BAR: nous avons
[VI]sualisé les données prétraitées, introduit une [ME]sure pour le
problème de classification, à savoir le taux d'erreur pour les
prédictions. Nous avons procédé avec une méthode de [RÉ]férence
(*baseline* en anglais) en utilisant le classificateur du plus proche
voisin vu en cours. Enfin, nous avons estimé les performances de ce
premier classificateur en calculant les [BAR]res d'erreurs sur de
nombreux échantillons d'ensembles d'apprentissage/de test.

Les prédictions obtenues sont assez robustes, ce qui n'est pas
surprenant étant donné que, à quelques valeurs aberrantes près, les
images sont bien contraintes (fond blanc, taille constante des images
et des fruits, ...).

La semaine prochaine nous verrons comment prétraiter un nouveau jeu de
données que vous aurez choisi; la semaine suivante nous testerons
d'autres classificateurs.

:::

+++ {"hidden": true, "nbgrader": {"grade": false, "grade_id": "cell-f2330dcf5f3ebc8d", "locked": true, "schema_version": 3, "solution": false, "task": false}}

Mettez à jour votre [rapport](index.md) et déposez votre travail.

Pour préparer la semaine prochaine, il vous reste à choisir un jeu de
données parmi ceux proposés. Pour cela ouvrez la feuille [jeux de
données](3_jeux_de_donnees.md).
