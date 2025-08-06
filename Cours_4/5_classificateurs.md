---
jupytext:
  text_representation:
    extension: .md
    format_name: myst
    format_version: 0.13
kernelspec:
  display_name: Python 3 (ipykernel)
  language: python
  name: python3
---

+++ {"nbgrader": {"grade": false, "grade_id": "cell-3876f910a24fe8a7", "locked": true, "schema_version": 3, "solution": false}}

# Classificateurs

+++ {"nbgrader": {"schema_version": 3, "solution": false, "grade": false, "locked": true, "task": false, "grade_id": "cell-65c63f4be1820d2e"}}

Dans cette feuille, nous allons explorer l'utilisation de plusieurs
classificateurs sur l'exemple des pommes et des bananes. Vous pourrez
ensuite les essayer sur votre jeu de données.

Commencons par charger les utilitaires et bibliothèques:

```{code-cell} ipython3
---
nbgrader:
  grade: true
  grade_id: cell-a2ccd1e13b05762c
  locked: false
  points: 0
  schema_version: 3
  solution: true
  task: false
---
from intro_science_donnees import *

## les utilitaires
%load_ext autoreload
%autoreload 2
from utilities import *

# Configuration intégration dans Jupyter
%matplotlib inline
```

+++ {"nbgrader": {"schema_version": 3, "solution": false, "grade": false, "locked": true, "task": false, "grade_id": "cell-875bebae978f4f5a"}}

## Chargement et préparation des données

+++ {"nbgrader": {"schema_version": 3, "solution": false, "grade": false, "locked": true, "task": false, "grade_id": "cell-ce0810dd4273ea24"}}

On charge le jeu de données prétraité (attributs rougeur et élongation
et classes des fruits). Cela correspond au fichier `attributs.csv` utilisé en Semaine3 :

```{code-cell} ipython3
---
nbgrader:
  grade: false
  grade_id: cell-e6d48e8b35c2d42a
  locked: true
  schema_version: 3
  solution: false
  task: false
---
import os.path
attributs_file = os.path.join(data.dir, 'attributs.csv')
df= pd.read_csv(attributs_file,index_col=0)

# standardisation
dfstd =  (df - df.mean()) / df.std()
dfstd['class'] = df['class']
```

+++ {"nbgrader": {"schema_version": 3, "solution": false, "grade": false, "locked": true, "task": false, "grade_id": "cell-24210bafac4b3490"}}

On partitionne le jeu de données en ensemble de test et
d'entraînement:

```{code-cell} ipython3
---
nbgrader:
  grade: false
  grade_id: cell-00b3f36097ec9704
  locked: true
  schema_version: 3
  solution: false
  task: false
---
X = dfstd[['redness', 'elongation']]
Y = dfstd['class']
#partition des images
train_index, test_index = split_data(X, Y, seed=3)

#partition de la table des attributs
Xtrain = X.iloc[train_index]
Xtest = X.iloc[test_index]
#partition de la table des étiquettes
Ytrain = Y.iloc[train_index]
Ytest = Y.iloc[test_index]
```

+++ {"nbgrader": {"schema_version": 3, "solution": false, "grade": false, "locked": true, "task": false, "grade_id": "cell-9e3cf5dde27fbb00"}}

## Classificateurs basés sur les exemples (*examples-based*)

+++ {"nbgrader": {"schema_version": 3, "solution": false, "grade": false, "locked": true, "task": false, "grade_id": "cell-f7f11edbe1e13a7d"}}

Nous allons maintenant voir comment appliquer des classificateurs
fournis par la librairie `scikit-learn`.  Commençons par le
classificateur plus proche voisin déjà vu en semaines 3 et 4.

+++ {"nbgrader": {"schema_version": 3, "solution": false, "grade": false, "locked": true, "task": false, "grade_id": "cell-28f37cb9aba3b0d6"}}

### KNN : $k$-plus proche voisins

```{code-cell} ipython3
---
nbgrader:
  grade: false
  grade_id: cell-786fada559c8c5e0
  locked: true
  schema_version: 3
  solution: false
  task: false
---
from sklearn.neighbors import KNeighborsClassifier

#définition du classificateur, ici on l'appelle classifier
# on choisit k=1
classifier = KNeighborsClassifier(n_neighbors=1)
# on l'ajuste aux données d'entrsainement
classifier.fit(Xtrain, Ytrain) 
# on calcule ensuite le taux d'erreur lors de l'entrainement et pour le test
Ytrain_predicted = classifier.predict(Xtrain)
Ytest_predicted = classifier.predict(Xtest)
# la fonction error_rate devrait etre présente dans votre utilities.py (TP3), sinon ajoutez-la
e_tr = error_rate(Ytrain, Ytrain_predicted)
e_te = error_rate(Ytest, Ytest_predicted)

print("Classificateur: 1 Nearest Neighbor")
print("Training error:", e_tr)
print("Test error:", e_te)
```

+++ {"nbgrader": {"grade": false, "grade_id": "cell-4db77bd51d290099", "locked": true, "schema_version": 3, "solution": false, "task": false}}

:::{admonition} Exercice

Quels sont les taux d'erreur pour l'ensemble d'entraînement et
l'ensemble de test ?

:::

+++ {"nbgrader": {"grade": true, "grade_id": "cell-2bcc05988216d1c5", "locked": false, "points": 0, "schema_version": 3, "solution": true, "task": false}}

BEGIN SOLUTION

0 pour l'ensemble d'entraînement et 0.2 pour l'ensemble de test

END SOLUTION

+++

On mémorise ces taux dans une table `error_rates` que l'on complétera
au fur et à mesure de cette feuille:

```{code-cell} ipython3
---
nbgrader:
  grade: false
  grade_id: cell-84331f5cb22a0f87
  locked: true
  schema_version: 3
  solution: false
  task: false
---
error_rates = pd.DataFrame([], columns=['entrainement', 'test'])
error_rates.loc["1 Nearest Neighbor",:] = [e_tr, e_te]
error_rates
```

+++ {"nbgrader": {"schema_version": 3, "solution": false, "grade": false, "locked": true, "task": false, "grade_id": "cell-2034d3a7e9dbbfad"}}

### Fenêtres de Parzen (*Parzen window* ou *radius neighbors*)

Pour ce classificateur, on ne fixe pas le nombre de voisins mais un
rayon $r$; la classe d'un élément $e$ est prédite par la classe
majoritaire parmi les éléments de l'ensemble d'entraînement dans la
sphère de centre $e$ et de rayon $r$.

:::{admonition} Exercice
1.  Complétez le code ci-dessous:
:::

```{code-cell} ipython3
---
nbgrader:
  grade: false
  grade_id: cell-64dfc640f023f84e
  locked: false
  schema_version: 3
  solution: true
  task: false
---
from sklearn.neighbors import RadiusNeighborsClassifier
classifier = RadiusNeighborsClassifier(radius=2.0)

# on l'ajuste aux données d'entrainement

### BEGIN SOLUTION
classifier.fit(Xtrain, Ytrain) 
### END SOLUTION

# on calcule ensuite le taux d'erreur lors de l'entrainement et pour le test

### BEGIN SOLUTION
Ytrain_predicted = classifier.predict(Xtrain)
Ytest_predicted = classifier.predict(Xtest)
### END SOLUTION

# on calcule les taux d'erreurs

### BEGIN SOLUTION
e_tr = error_rate(Ytrain, Ytrain_predicted)
e_te = error_rate(Ytest, Ytest_predicted)
### END SOLUTION

print("Classificateur: Parzen Window")
print("Training error:", e_tr)
print("Test error:", e_te)
```

+++ {"nbgrader": {"schema_version": 3, "solution": false, "grade": false, "locked": true, "task": false, "grade_id": "cell-540f1e8f9850f69f"}}

::::{admonition}

2.  Complétez la table `error_rates` avec ce modèle, en rajoutant une
    ligne d'index `Parzen Window`.

    :::{admonition} Indication
     
    Utiliser `.loc` comme ci-dessus.
     
    :::

::::

```{code-cell} ipython3
---
nbgrader:
  grade: false
  grade_id: cell-4274f47e142d9ed1
  locked: false
  schema_version: 3
  solution: true
  task: false
---
### BEGIN SOLUTION
error_rates.loc["Parzen Window", :] = [e_tr, e_te]
### END SOLUTION 
error_rates
```

```{code-cell} ipython3
---
nbgrader:
  grade: true
  grade_id: cell-6ac30547e91d336f
  locked: true
  points: 2
  schema_version: 3
  solution: false
  task: false
---
assert isinstance(error_rates, pd.DataFrame)
assert list(error_rates.columns) == ['entrainement', 'test']
assert list(error_rates.index) == ['1 Nearest Neighbor', 'Parzen Window']
assert (0 <= error_rates).all(axis=None), "Les taux d'erreurs doivent être positifs"
assert (error_rates <= 1).all(axis=None), "Les taux d'erreurs doivent être inférieur à 1"
```

+++ {"nbgrader": {"grade": false, "grade_id": "cell-7ca6c7b760e2f6d3", "locked": true, "schema_version": 3, "solution": false, "task": false}}

:::{admonition} 

4.  $\clubsuit$ Faites varier le rayon $r$. Qu'observez vous quand le
    rayon est grand ? petit ? Comment interprétez-vous ces phénomènes?
    Que signifie un taux d'erreur de 0.5 ? Est-ce un bon taux d'erreur?

	Vous pouvez ajouter des modèles à la table `error_rates` s'ils
    vous semblent pertinents. 

:::

+++ {"nbgrader": {"grade": true, "grade_id": "cell-77915ac0dc089d51", "locked": false, "points": 3, "schema_version": 3, "solution": true, "task": false}}

BEGIN SOLUTION

Si on réduit le rayon on risque de n'avoir aucun voisin autour de
certains éléments, et donc d'être incapable de prédire leur
classe. Réciproquement, si on augmente trop le rayon, ce sera la
classe majoritaire de l'ensemble d'entraînement qui primera. Ici, ce
sera une chance sur deux d'avoir une pomme ou une banane.

Un taux d'erreur de 0.5 signifie que la prédiction est erronée une
fois sur deux. C'est le même taux d'erreur -- dans ce cas -- que si on
faisait les prédictions en tirant au hasard.

END SOLUTION

+++ {"nbgrader": {"schema_version": 3, "solution": false, "grade": false, "locked": true, "task": false, "grade_id": "cell-7474d5437867f93b"}}

## Classificateurs basés sur les attributs (*feature based*)

+++ {"nbgrader": {"schema_version": 3, "solution": false, "grade": false, "locked": true, "task": false, "grade_id": "cell-bc351a36f5734e8b"}}

### Régression linéaire

+++ {"nbgrader": {"schema_version": 3, "solution": true, "grade": true, "locked": false, "task": false, "points": 1, "grade_id": "cell-aa0635012d566877"}}

:::{admonition} Exercice

Pourquoi ne peut-on pas appliquer la méthode de régression linéaire
pour classer nos pommes et nos bananes ?

:::

BEGIN SOLUTION

Dans une régression linéaire, l'étiquette est une combinaison linéaire
des attributs, donc une donnée continue. Dans notre problème de
classification, l'étiquette est une donnée discrète: les classes que
l'on cherche.

END SOLUTION

+++ {"nbgrader": {"schema_version": 3, "solution": false, "grade": false, "locked": true, "task": false, "grade_id": "cell-f3fe417cf16e9bb2"}}

### Arbres de décision

+++ {"nbgrader": {"schema_version": 3, "solution": false, "grade": false, "locked": true, "task": false, "grade_id": "cell-0c0e203b37439b49"}}

Les arbres de décison correspondent à des modèles avec des décisions
imbriquées où chaque noeud teste une condition sur une variable.  Les
étiquettes se trouvent aux feuilles.

+++ {"nbgrader": {"schema_version": 3, "solution": false, "grade": false, "locked": true, "task": false, "grade_id": "cell-da133a018c6e8417"}}

:::{admonition} Exercice

1.  Complétez le code ci-dessous.

:::

```{code-cell} ipython3
---
nbgrader:
  grade: false
  grade_id: cell-8e19513e3f66e21a
  locked: false
  schema_version: 3
  solution: true
  task: false
---
from sklearn import tree

classifier = tree.DecisionTreeClassifier()
# on l'ajuste aux données d'entrainement

### BEGIN SOLUTION
classifier.fit(Xtrain, Ytrain) 
### END SOLUTION

# on calcule les prédictions du classifieur sur les ensembles d'entrainement et de test

### BEGIN SOLUTION
Ytrain_predicted = classifier.predict(Xtrain)
Ytest_predicted = classifier.predict(Xtest)
### END SOLUTION

# on calcule les taux d'erreurs

### BEGIN SOLUTION
e_tr = error_rate(Ytrain, Ytrain_predicted)
e_te = error_rate(Ytest, Ytest_predicted)
### END SOLUTION


print("Classificateur: Arbre de decision")
print("Training error:", e_tr)
print("Test error:", e_te)
```

+++ {"nbgrader": {"schema_version": 3, "solution": false, "grade": false, "locked": true, "task": false, "grade_id": "cell-d818ab75031ccf3c"}}

:::{admonition}
2.  Complétez la table `error_rates` avec ce modèle.
:::

```{code-cell} ipython3
---
nbgrader:
  grade: false
  grade_id: cell-b2218cbf456bd91c
  locked: false
  schema_version: 3
  solution: true
  task: false
---
### BEGIN SOLUTION
error_rates.loc['Decision Tree', :] = [e_tr, e_te]
### END SOLUTION 
print(error_rates)
```

```{code-cell} ipython3
---
nbgrader:
  grade: true
  grade_id: cell-57894376c13e530a
  locked: true
  points: 2
  schema_version: 3
  solution: false
  task: false
tags: []
---
assert isinstance(error_rates, pd.DataFrame)
assert list(error_rates.columns) == ['entrainement', 'test']
assert error_rates.shape[0] >= 3
assert (0 <= error_rates).all(axis=None), "Les taux d'erreurs doivent être positifs"
assert (error_rates <= 1).all(axis=None), "Les taux d'erreurs doivent être inférieur à 1"
```

+++ {"nbgrader": {"schema_version": 3, "solution": false, "grade": false, "locked": true, "task": false, "grade_id": "cell-f1f775a2ccb77c41"}}

:::{admonition}
3.  Représentez l'arbre de décision comme vu lors du CM5.
:::

```{code-cell} ipython3
---
nbgrader:
  grade: true
  grade_id: cell-e4ce3f1406e9fe61
  locked: false
  points: 1
  schema_version: 3
  solution: true
  task: false
tags: []
---
import matplotlib.pyplot as plt

plt.figure(figsize=(12,12)) 
### BEGIN SOLUTION
tree.plot_tree(classifier, fontsize=10) 
### END SOLUTION
plt.show()
```

+++ {"nbgrader": {"schema_version": 3, "solution": true, "grade": true, "locked": false, "task": false, "points": 2, "grade_id": "cell-316a87fad1287712"}}

:::{admonition}

4.  Interprétez cette figure. Combien de critère(s) ont été pris en
    compte pour séparer les pommes des bananes ? Quel est le premier
    critère (attribut et valeur seuil) de séparation des échantillons?
    Que signifie une mesure de gini à 0.0 ?

:::

BEGIN SOLUTION

L'arbre n'a qu'un nœud interne car il n'y a qu'un critère de
séparation des échantillons, selon que l'attribut `X[1]` --
l'élongation après standardisation -- est supérieur ou inférieur à
0.289.

Sur la branche gauche, on trouve les échantillons pour lesquels
l'élongation est inférieure au seuil de 0.289, à droite les
autres. Ici la classification est parfaite dès l'application de ce
critère: les pommes sont à gauche, les bananes à droite.

Le critère de gini mesure l'impureté du jeu de données. À la fin on a
bien tout classé donc les gini sont à 0. Au début on n'a rien classé,
donc le gini max est à 0.5 (50% mal classé). De part et d'autres de
l'arbre on classe cinq fruits; cela aurait pu être une valeur
différente. Une fois que c'est parfaitement classé on à une mesure de gini à 0.

On est sûrement dans une situation de surapprentissage (*overfitting*)
sur l'ensemble d'entraînement.

END SOLUTION

+++ {"nbgrader": {"schema_version": 3, "solution": false, "grade": false, "locked": true, "task": false, "grade_id": "cell-ff5d2dccfd4a6505"}}

### Perceptron

+++ {"nbgrader": {"schema_version": 3, "solution": false, "grade": false, "locked": true, "task": false, "grade_id": "cell-e4a08d06646c875e"}}

Le perceptron est un réseau de neurones artificiels à une seule couche
et donc avec une capacité de modélisation limitée; pour le problème
qui nous intéresse cela est suffisant. Pour plus de détails, revenez
au [cours](CM5.md)

:::{admonition} Exercice

1.  Complétez le code ci-dessous, où l'on définit un modèle de type
    `Perceptron` avec comme paramètres $10^{-3}$ pour la tolérence,
    $36$ pour l'état aléatoire (*random state*) et 100 époques
    (*max_iter*)

:::

```{code-cell} ipython3
---
editable: true
nbgrader:
  grade: false
  grade_id: cell-c6bfeee5a4a966cc
  locked: false
  schema_version: 3
  solution: true
  task: false
slideshow:
  slide_type: ''
tags: []
---
from sklearn.linear_model import Perceptron

# définition du modèle de classificateur
### BEGIN SOLUTION
classifier = Perceptron(tol=1e-3, random_state=36, max_iter=100)
### END SOLUTION
# on l'ajuste aux données d'entrainement

### BEGIN SOLUTION
classifier.fit(Xtrain, Ytrain) 
### END SOLUTION

# on calcule ensuite le taux d'erreur lors de l'entrainement et pour le test

### BEGIN SOLUTION
Ytrain_predicted = classifier.predict(Xtrain)
Ytest_predicted = classifier.predict(Xtest)
### END SOLUTION

# on calcule les taux d'erreurs

### BEGIN SOLUTION
e_tr = error_rate(Ytrain, Ytrain_predicted)
e_te = error_rate(Ytest, Ytest_predicted)
### END SOLUTION
print("Classificateur: Perceptron")
print("Training error:", e_tr)
print("Test error:", e_te)
```

+++ {"nbgrader": {"schema_version": 3, "solution": true, "grade": true, "locked": false, "task": false, "grade_id": "cell-f8994015ecc492d3", "points": 1}}

:::{admonition}

2.  Lisez la documentation de `Perceptron`. À quoi correspond le
    paramètre `random_state` ?

BEGIN SOLUTION

Ce paramètre permet d'initialiser le générateur pseudo aléatoire, pour
que les valeurs obtenues soient reproductible entre la correction et
le résultat des étudiants

END SOLUTION

:::

```{code-cell} ipython3
---
nbgrader:
  grade: false
  grade_id: cell-4f0cec434737cda7
  locked: false
  schema_version: 3
  solution: true
  task: false
---
### BEGIN SOLUTION
Perceptron?
### END SOLUTION
```

+++ {"nbgrader": {"schema_version": 3, "solution": false, "grade": false, "locked": true, "task": false, "grade_id": "cell-65470533b4335e5a"}}

:::{admonition}
3.  Complétez la table `error_rates` avec ce modèle.
:::

```{code-cell} ipython3
---
nbgrader:
  grade: false
  grade_id: cell-cfe370c6b70f6d27
  locked: false
  schema_version: 3
  solution: true
  task: false
---
### BEGIN SOLUTION
error_rates.loc["Perceptron", :] = [e_tr, e_te]
### END SOLUTION 
error_rates
```

```{code-cell} ipython3
---
nbgrader:
  grade: true
  grade_id: cell-b72fa191a2a82889
  locked: true
  points: 1
  schema_version: 3
  solution: false
  task: false
---
assert error_rates.shape[0] >= 4
assert error_rates.shape[1] == 2
```

+++ {"nbgrader": {"schema_version": 3, "solution": false, "grade": false, "locked": true, "task": false, "grade_id": "cell-b546e3375477b608"}}

## $\clubsuit$ Points bonus : construction du classificateur «une règle» (*One Rule*)

Faites cette partie ou bien passez directement à la conclusion.

:::{admonition} Exercice

1.  Créez votre premier classificateur `OneRule` qui:
    - sélectionne le "bon" attribut (rougeur ou élongation pour le
      problème des pommes/bananes), appelé $G$ (pour *good*). C'est
      l'attribut qui est le plus corrélé (en valeur absolue, toujours
      !)  aux valeurs cibles $y = ± 1$;
    - détermine une valeur seuil (*threshold*);
    - utilise l'attribut `G` et le seuil pour prédire la classe des
      éléments.
            
    Un canevas de la classe `OneRule` est fournit dans le fichier
    `utilities.py`; vous pouvez le compléter ou bien la programmer
    entièrement vous même.
     
    Ce classificateur est-il basé sur les attributs ou sur les exemples?

:::

```{code-cell} ipython3
---
nbgrader:
  grade: false
  grade_id: cell-f300c99cf16ddefb
  locked: true
  schema_version: 3
  solution: false
  task: false
tags: []
---
from utilities import *
```

```{code-cell} ipython3
---
nbgrader:
  grade: false
  grade_id: cell-b72b2907842cb7fb
  locked: true
  schema_version: 3
  solution: false
  task: false
---
# Use this code to test your classifier
classifier = OneRule()
classifier.fit(Xtrain, Ytrain) 
Ytrain_predicted = classifier.predict(Xtrain)
Ytest_predicted = classifier.predict(Xtest)
e_tr = error_rate(Ytrain, Ytrain_predicted)
e_te = error_rate(Ytest, Ytest_predicted)
print("Classificateur: One rule")
print("Training error:", e_tr)
print("Test error:", e_te)
```

+++ {"tags": ["instructor"]}

:::{todo} 2024-2025
TODO
- Show the source of `OneRule.fit` to help with the grading.
- Use a task cell for the grading; typically on the cell showing the source
- Afficher la valeur de la corrélation entre l'attribut choisi et la
  réalité terrain
- Barème

:::

+++ {"nbgrader": {"schema_version": 3, "solution": false, "grade": false, "locked": true, "task": false, "grade_id": "cell-472a8c23ef803ec9"}}

:::{admonition}

2.  Complétez la table `error_rates` avec ce modèle.

```{code-cell} ipython3
---
nbgrader:
  grade: true
  grade_id: cell-7b189e436af168e3
  locked: false
  points: 3
  schema_version: 3
  solution: true
  task: false
---
### BEGIN SOLUTION
error_rates.loc["One Rule", :] = [e_tr, e_te]
#Noter cette question sur 3 points
### END SOLUTION 
print(error_rates)
```

```{code-cell} ipython3
---
nbgrader:
  grade: true
  grade_id: cell-14c847f98a88a373
  locked: true
  points: 0
  schema_version: 3
  solution: false
  task: false
---
assert error_rates.shape[0] >= 5
assert error_rates.shape[1] == 2
```

```{code-cell} ipython3
---
nbgrader:
  grade: false
  grade_id: cell-587a9581023e668d
  locked: true
  schema_version: 3
  solution: false
  task: false
---
# On charge les images
dataset_dir = os.path.join(data.dir, 'ApplesAndBananasSimple')
images = load_images(dataset_dir, "*.png")
# This is what you get as decision boundary.
# The training examples are shown as white circles and the test examples are blue squares.
make_scatter_plot(X, images.apply(transparent_background_filter),
                  [], test_index, 
                  predicted_labels='GroundTruth',
                  feat = classifier.attribute, theta=classifier.theta, axis='square')
```

+++ {"nbgrader": {"grade": false, "grade_id": "cell-1b8779ac28a26c59", "locked": true, "schema_version": 3, "solution": false, "task": false}}

:::{admonition}

3.  Comparez avec ce que vous auriez obtenu en utilisant les deux
    attributs avec le même poids lors de la décision de classe.

:::

```{code-cell} ipython3
---
nbgrader:
  grade: false
  grade_id: cell-d0e8bd2a9132fea6
  locked: true
  schema_version: 3
  solution: false
  task: false
---
make_scatter_plot(X, images.apply(transparent_background_filter),
                  [], test_index, 
                  predicted_labels='GroundTruth',
                  show_diag=True, axis='square')
```

+++ {"nbgrader": {"schema_version": 3, "solution": false, "grade": false, "locked": true, "task": false, "grade_id": "cell-28e6ef8e4fa12a3c"}}

### Conclusion

+++ {"nbgrader": {"grade": false, "grade_id": "cell-1b50f7767c53d39b", "locked": true, "schema_version": 3, "solution": false, "task": false}}

::::{admonition} Exercice

Comparez les taux d'erreur de vos différents classificateurs, lors de
l'entraînement et du test et pour le problème des pommes et des
bananes.

:::{tip} Indications

- Vous commencerez par *observer* les différents taux d'erreurs
  d'entrainement et d'apprentissage de vos classificateurs.
- Vous interpréterez le résultat en expliquant quel est le meilleur
  classificateur pour les pommes/bananes.

:::

::::

+++ {"nbgrader": {"grade": true, "grade_id": "cell-a326ec80e8758fb8", "locked": false, "points": 2, "schema_version": 3, "solution": true, "task": false}}

BEGIN SOLUTION

Nous avons pour les 5 classificateur un taux d'erreur d'entrainement
à 0. Et pour la plupart des classificateur un taux d'erreur de test à
0.2 sauf pour le perceptron qui est à 0.1. Dans notre cas, le
perceptron est celui qui a la plus faible erreur.

Interprétation: le perceptron est le classificateur le plus pertinent
pour le jeu de données pommes/banane. On pourrait faire la meme
comparaison pour notre jeu de données à nous !!


END SOLUTION

+++ {"nbgrader": {"schema_version": 3, "solution": false, "grade": false, "locked": true, "task": false, "grade_id": "cell-466bf7addb6e465a"}}

Dans cette feuille vous avez découvert comment utiliser un certain
nombre de classificateurs, voire comment implanter le vôtre, et
comment jouer sur les paramètres de ces classificateurs (par exemple
la tolérance du perceptron ou le nombre de voisins du KNN) pour
essayer d'optimiser leur performance.

Mettez à jour votre rapport et déposez votre travail.

+++ {"nbgrader": {"schema_version": 3, "solution": false, "grade": false, "locked": true, "task": false, "grade_id": "cell-466bf7addb6e465b"}}

Vous êtes maintenant prêts pour revenir à votre [analyse de
données](4_analyse_de_donnees.md) pour mettre en œuvre ces
classificateurs sur votre jeu de données.

**Dans ce premier projet, on vous demande de choisir un seul
classificateur, ainsi que ses paramètres**. Nous verrons dans la
seconde partie de l'UE comment comparer systématiquement les
classificateurs.
