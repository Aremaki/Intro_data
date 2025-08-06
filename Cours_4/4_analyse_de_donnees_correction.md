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

# VI-ME-RÉ-BAR sur vos propres données!

+++ {"nbgrader": {"grade": false, "grade_id": "cell-3b25fe1716dd8293", "locked": true, "schema_version": 3, "solution": false, "task": false}}

**Instructions**:
- Ci-dessous, mettez ici une description de votre jeu de données: lequel avez vous choisi ?
- Quel est le défi ? Intuitivement quels critères pourraient
  permettre de distinguer les deux classes d'images?

+++ {"nbgrader": {"grade": true, "grade_id": "cell-96350e0e04c4d91f", "locked": false, "points": 3, "schema_version": 3, "solution": true, "task": false}}

BEGIN SOLUTION

Nous avons choisir le jeu de données consistant en dix images
de poules et dix images de canards.

Les deux espèces ont des
représentants de couleurs variées; il ne paraît donc pas évident
a priori de les séparer sur des critères de couleur. Les canards
pourraient être plus allongés que les poules. L'attribut
`elongation` est peut-être encore pertinent.

END SOLUTION

```{code-cell} ipython3
---
nbgrader:
  grade: false
  grade_id: cell-f463237384c14d8c
  locked: true
  schema_version: 3
  solution: false
  task: false
---
from intro_science_donnees import *
## les utilitaires
%load_ext autoreload
%autoreload 2
from utilities import *
# Graphs and visualization library
import seaborn as sns; sns.set()      
# Configuration intégration dans Jupyter
%matplotlib inline
```

+++ {"nbgrader": {"schema_version": 3, "solution": false, "grade": false, "locked": true, "task": false, "grade_id": "cell-1e377d9f288ab8e0"}}

## Étape 1: prétraitement et [VI]sualisation

+++

Le jeu de données consiste en les images suivantes:

**Instruction :** Chargez votre jeu de données comme dans la feuille
`3_jeux_de_donnees.md` de la semaine dernière, en stockant les
images dans la variables `images` et en les affichant.

```{code-cell} ipython3
---
nbgrader:
  grade: false
  grade_id: cell-596455595966feb5
  locked: false
  schema_version: 3
  solution: true
  task: false
---
### BEGIN SOLUTION
dataset_dir = os.path.join(data.dir, 'Farm')
images = load_images(dataset_dir, "*.jpeg")
image_grid(images, titles=images.index)
### END SOLUTION
```

```{code-cell} ipython3
---
nbgrader:
  grade: true
  grade_id: cell-d3b1c03f1fbc66c4
  locked: true
  points: 1
  schema_version: 3
  solution: false
  task: false
---
assert isinstance(images, pd.Series)
assert len(images) == 20
```

+++ {"nbgrader": {"schema_version": 3, "solution": false, "grade": false, "locked": true, "task": false, "grade_id": "cell-1ad9ea64fc9cfd94"}}

### Prétraitement

+++ {"nbgrader": {"schema_version": 3, "solution": false, "grade": false, "locked": true, "task": false, "grade_id": "cell-c5eeea84f126a6a9"}}

Les données sont très souvent prétraitées c'est-à-dire **résumées
selon différentes caractéristiques** : chaque élément du jeu de
données est décrit par un ensemble [**d'attributs**](https://en.wikipedia.org/wiki/Feature_(machine_learning))
-- propriétés ou caractéristiques mesurables de cet élément ; pour un
animal, cela peut être sa taille, sa température corporelle, etc.

C'est également le cas dans notre jeu de données : une image est
décrite par le couleur de chacun de ses pixels. Cependant les pixels
sont trop nombreux pour nos besoins. Nous voulons comme la semaine
dernière les remplacer par quelques attributs mesurant quelques
propriétés essentielles de l'image, comme sa couleur ou sa forme
moyenne: ce sont les données prétraitées.

La semaine dernière, les données prétraitées vous ont été fournies
pour les pommes et les bananes.
Cette semaine, grâce aux trois feuilles précédentes, vous avez les
outils et connaissances nécessaires pour effectuer le prétraitement 
directement vous-même:

- la feuille de rappel sur la [gestion de tableaux](1_tableaux.md); 
- la feuille sur le [traitement des images](2_images.md);
- la feuille sur l'[extraction d'attributs](3_extraction_d_attributs.md).

Pour commencer, la table ci-dessous contient les attributs `redness`
et `elongation` -- tels que vous les avez défini dans la feuille
[extraction d'attributs](3_extraction_d_attributs.md) -- appliqués à
votre jeu de données :

```{code-cell} ipython3
---
code_folding: []
nbgrader:
  grade: false
  grade_id: cell-4b826c34cfe02997
  locked: true
  schema_version: 3
  solution: false
  task: false
---
df = pd.DataFrame({
        'redness':    images.apply(redness),
        'elongation': images.apply(elongation),
        'class':      images.index.map(lambda name: 1 if name[0] == 'a' else -1),
})
df
```

+++ {"nbgrader": {"grade": false, "grade_id": "cell-3ea685b93ca235c7", "locked": true, "schema_version": 3, "solution": false, "task": false}}

::::{admonition} Exercice

1.  Implémentez dans `utilities.py` au moins deux nouveaux attributs
    adaptés à votre jeu de données. Si vous en avez besoin pour les
    tests par exemple, vous pouvez utiliser les cellules ci-dessous
    voire en créer de nouvelles.

    :::{tip} Indications
     
    Vous pouvez par exemple vous inspirer
    - des attributes existants comme `redness`;
    - des exemples donnés dans le cours: *matched filter*, analyse en
      composantes principales (PCA).
     
    :::

::::

```{code-cell} ipython3
---
nbgrader:
  grade: false
  grade_id: cell-90320016ffc3a6b2
  locked: false
  schema_version: 3
  solution: true
  task: false
---
### BEGIN SOLUTION
# Calcule puis affiche une image représentative des images de poules,
# respectivement de canard.

# Ici l'image représentative est calculée par moyennage des images
correlation_average_A = MatchedFilter(images[:10])
correlation_average_B = MatchedFilter(images[10:])
display(correlation_average_A.show())
display(correlation_average_B.show())

# Ici l'image représentative est calculée en prenant la composante principale des images
correlation_PC_A = PCAFilter(images[:10])
correlation_PC_B = PCAFilter(images[10:])
display(correlation_PC_A.show())
display(correlation_PC_B.show())
### END SOLUTION
```

```{code-cell} ipython3
---
nbgrader:
  grade: false
  grade_id: cell-90320016ffc3a6b3
  locked: false
  schema_version: 3
  solution: true
  task: false
---
### BEGIN SOLUTION
# Pour les deux attributs suivants, le principe est de corréler
# l'image en argument avec l'image représentative des poules
# et celle des canards et de faire la différence

def correlation_average(img):
    return correlation_average_A.match(img) - correlation_average_B.match(img)

def correlation_PC(img):
    return correlation_PC_A.match(img) - correlation_PC_B.match(img)

### END SOLUTION
```

+++ {"nbgrader": {"grade": false, "grade_id": "cell-4a701722d7649d16", "locked": true, "schema_version": 3, "solution": false, "task": false}}

:::{admonition}

2.  Comment avez-vous choisis ces attributs ? Quelle était votre motivation ?

:::

+++ {"nbgrader": {"grade": true, "grade_id": "cell-91da4c6a22145c84", "locked": false, "points": 2, "schema_version": 3, "solution": true, "task": false}}

   BEGIN SOLUTION
   
   Par curiosité du fonctionnement des deux attributs vus en cours!
   Et aussi parce que les critères de couleurs n'étant a priori pas
   trop pertinent, il paraît plausible de jouer plutôt sur la forme.
     
   END SOLUTION

+++ {"nbgrader": {"grade": false, "grade_id": "cell-7978fcc57a3231fd", "locked": true, "schema_version": 3, "solution": false, "task": false}}

:::{admonition}

3.  Affichez le code de vos nouveaux attributs ici, en utilisant `show_source`.

:::

```{code-cell} ipython3
---
nbgrader:
  grade: true
  grade_id: cell-431dcb3869e672c0
  locked: false
  points: 3
  schema_version: 3
  solution: true
  task: false
---
### BEGIN SOLUTION
# show_source(attribut1)
### END SOLUTION
```

```{code-cell} ipython3
---
nbgrader:
  grade: true
  grade_id: cell-0bb9313d2345f7a7
  locked: false
  points: 3
  schema_version: 3
  solution: true
  task: false
---
### BEGIN SOLUTION
# show_source(attribut2)
### END SOLUTION
```

+++ {"nbgrader": {"schema_version": 3, "solution": false, "grade": false, "locked": true, "task": false, "grade_id": "cell-d144e561c7a8d7d9"}}

:::{admonition}

4.  Ajoutez une colonne par attribut dans la table `df`, en conservant
    les précédents.

:::

```{code-cell} ipython3
---
nbgrader:
  grade: false
  grade_id: cell-d933a673c19c7e6d
  locked: false
  schema_version: 3
  solution: true
  task: false
---
### BEGIN SOLUTION
df['correlation average'] = images.apply(correlation_average)
df['correlation PC'] = images.apply(correlation_PC)
### END SOLUTION
```

+++ {"nbgrader": {"schema_version": 3, "solution": false, "grade": false, "locked": true, "task": false, "grade_id": "cell-d635e7502cb91b2a"}}

Vérifications:
- la table d'origine est préservée:

```{code-cell} ipython3
---
nbgrader:
  grade: true
  grade_id: cell-105a1d4f853b203c
  locked: true
  points: 1
  schema_version: 3
  solution: false
  task: false
---
assert len(df[df['class'] ==  1]) == 10
assert len(df[df['class'] == -1]) == 10
assert 'redness' in df.columns
assert 'elongation' in df.columns
```

+++ {"nbgrader": {"schema_version": 3, "solution": false, "grade": false, "locked": true, "task": false, "grade_id": "cell-86b1db13ae3622b1"}}

- Nouveaux attributs:

```{code-cell} ipython3
---
nbgrader:
  grade: true
  grade_id: cell-d8f0986d0b430798
  locked: true
  points: 1
  schema_version: 3
  solution: false
  task: false
---
assert len(df.columns) > 3, "Ajoutez au moins un attribut!"
assert df.notna().all(axis=None), "Valeurs manquantes!"
for attribute in df.columns[3:]:
    assert pd.api.types.is_numeric_dtype(df[attribute]), \
        f"L'attribut {attribute} n'est pas numérique"
```

```{code-cell} ipython3
---
nbgrader:
  grade: true
  grade_id: cell-03e40d6a322dfc9d
  locked: true
  points: 1
  schema_version: 3
  solution: false
  task: false
---
assert len(df.columns) > 4, "Gagnez un point en ajoutant un autre attribut"
```

+++ {"nbgrader": {"schema_version": 3, "solution": false, "grade": false, "locked": true, "task": false, "grade_id": "cell-592f7c21def71b06"}}

:::{admonition} Exercice

5.  Standardisez les colonnes à l'exception de la colonne `class`,
    afin de calculer les corrélations entre colonnes.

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
dfstd['class'] = df['class']
### END SOLUTION
dfstd
```

+++ {"nbgrader": {"schema_version": 3, "solution": false, "grade": false, "locked": true, "task": false, "grade_id": "cell-feea0a235f81712c"}}

Vérifions :

```{code-cell} ipython3
---
nbgrader:
  grade: false
  grade_id: cell-69e2c8c203efb549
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
  grade_id: cell-b6120056f2331c33
  locked: true
  points: 1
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

+++ {"nbgrader": {"schema_version": 3, "solution": false, "grade": false, "locked": true, "task": false, "grade_id": "cell-16a95948fd5c0ef3"}}

Le prétraitement est terminé!

+++ {"nbgrader": {"schema_version": 3, "solution": false, "grade": false, "locked": true, "task": false, "grade_id": "cell-043c3e7edafa0af9"}}

### Visualisation

+++ {"nbgrader": {"schema_version": 3, "solution": false, "grade": false, "locked": true, "task": false, "grade_id": "cell-eb183dfd2fb60a40"}}

:::{admonition} Exercice

1.  Extrayez quelques statistiques de base du tableau de données:

:::

```{code-cell} ipython3
---
nbgrader:
  grade: false
  grade_id: cell-5adf965bf26113e8
  locked: false
  schema_version: 3
  solution: true
  task: false
---
### BEGIN SOLUTION
df.describe()
### END SOLUTION
```

+++ {"nbgrader": {"schema_version": 3, "solution": false, "grade": false, "locked": true, "task": false, "grade_id": "cell-6c7b07fdc56a1970"}}

:::{admonition}

2.  Visualisez le tableau de données sous forme de carte de chaleur (*heat map*):

:::

```{code-cell} ipython3
---
nbgrader:
  grade: false
  grade_id: cell-59b086b9a7351acb
  locked: false
  schema_version: 3
  solution: true
  task: false
---
### BEGIN SOLUTION
df.style.background_gradient(cmap='coolwarm')
### END SOLUTION
```

+++ {"nbgrader": {"schema_version": 3, "solution": false, "grade": false, "locked": true, "task": false, "grade_id": "cell-dee09fc8d9185846"}}

:::{admonition}

3.  Visualisez de même sa matrice de corrélation:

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
df.corr().style.background_gradient(cmap='coolwarm', axis=None)
### END SOLUTION
```

+++ {"nbgrader": {"schema_version": 3, "solution": false, "grade": false, "locked": true, "task": false, "grade_id": "cell-6e71eda9745ba384"}}

:::{admonition}

4.  Affichez le nuage de points (*scatter plot*) pour toutes les paires d'attributs:

:::

```{code-cell} ipython3
---
nbgrader:
  grade: false
  grade_id: cell-10bd824917033e6a
  locked: false
  schema_version: 3
  solution: true
  task: false
---
### BEGIN SOLUTION
sns.pairplot(dfstd, hue="class", diag_kind="hist", palette='coolwarm');

### END SOLUTION
```

+++ {"nbgrader": {"schema_version": 3, "solution": false, "grade": false, "locked": true, "task": false, "grade_id": "cell-bca3d5b71feb6ff1"}}

### Observations

:::{admonition} Exercice

Décrivez ici vos observations: corrélations apparentes
ou pas, interprétation de ces corrélations à partir du nuage de
points, etc. Est-ce que les attributs choisis semblent suffisants?
Quel attribut semble le plus discriminant? Est-ce qu'un seul d'entre
eux suffirait?

:::

+++ {"nbgrader": {"schema_version": 3, "solution": true, "grade": true, "locked": false, "task": false, "points": 4, "grade_id": "cell-e22718dde2cfd4ba"}}

BEGIN SOLUTION

Bareme: 1 point si il y a des matries de correlation et les pairplots avant/ 2 points pour l'observation correcte des correlations/ 1 point si bonne discussion sur l'attribut le plus discriminant ou si un seul suffit et que c'est discuté.

La rougeur et l'élongation sont finalement assez (anti)-corrélées
avec la classe, mais il y a beaucoup de valeurs aberrantes.

La corrélation avec la composante principale est très décevante.

En revanche, l'attribut `correlation_average` est complètement
discriminant et suffit à lui tout seul.

END SOLUTION

+++ {"nbgrader": {"schema_version": 3, "solution": false, "grade": false, "locked": true, "task": false, "grade_id": "cell-2668dce82b589f34"}}

## Étape 2: [ME]sure de performance (*[ME]tric*)

+++ {"nbgrader": {"schema_version": 3, "solution": false, "grade": false, "locked": true, "task": false, "grade_id": "cell-fe6ef77774bf777c"}}

### Partition (*split*) du jeu de données en ensemble d'entraînement et ensemble de test

+++ {"nbgrader": {"schema_version": 3, "solution": false, "grade": false, "locked": true, "task": false, "grade_id": "cell-1a09d1e1733ada10"}}

:::{admonition} Exercice

1.  Extrayez, depuis `dfstd`, les deux attributs choisis dans `X` et
    la vérité terrain dans `Y`:

:::

```{code-cell} ipython3
---
nbgrader:
  grade: false
  grade_id: cell-fb5cd75f3de3a8a2
  locked: false
  schema_version: 3
  solution: true
  task: false
---
### BEGIN SOLUTION
X = dfstd[['correlation average', 'correlation PC']]
Y = dfstd['class']
### END SOLUTION
```

Vérifions:

```{code-cell} ipython3
---
nbgrader:
  grade: true
  grade_id: cell-666625af65184ae8
  locked: true
  points: 1
  schema_version: 3
  solution: false
  task: false
---
assert isinstance(X, pd.DataFrame), "X n'est pas une table Pandas"
assert X.shape == (20,2), "X n'est pas de la bonne taille"
assert set(X.columns) != {'redness', 'elongation'}
```

```{code-cell} ipython3
---
nbgrader:
  grade: true
  grade_id: cell-6155db153be32033
  locked: true
  points: 1
  schema_version: 3
  solution: false
  task: false
---
assert 'redness' not in X.columns and 'elongation' not in X.columns, \
   "Pour un point de plus: ne réutilisez ni la rougeur, ni l'élongation"
```

+++ {"nbgrader": {"schema_version": 3, "solution": false, "grade": false, "locked": true, "task": false, "grade_id": "cell-672066b540b7e27b"}}

:::{admonition}

2.  Maintenant partitionnez l'index des images en ensemble
    d'entraînement (`train_index`) et ensemble de test
    (`test_index`). Récupérez les attributs et classes de vos images
    selon l'ensemble d'entraînement `(Xtrain, Ytrain)` et celui de
    test `(Xtest, Ytest)`.

:::

```{code-cell} ipython3
---
nbgrader:
  grade: false
  grade_id: cell-240f317e24d0e8c5
  locked: false
  schema_version: 3
  solution: true
  task: false
---
### BEGIN SOLUTION
train_index, test_index = split_data(X, Y, verbose = True, seed=0)
Xtrain, Xtest = X.iloc[train_index], X.iloc[test_index]
Ytrain, Ytest = Y.iloc[train_index], Y.iloc[test_index]
### END SOLUTION
```

```{code-cell} ipython3
---
nbgrader:
  grade: true
  grade_id: cell-3be096fc97970fbc
  locked: true
  points: 1
  schema_version: 3
  solution: false
  task: false
---
assert train_index.shape == test_index.shape
assert list(sorted(np.concatenate([train_index, test_index]))) == list(range(20))

assert Xtest.shape == Xtrain.shape
assert pd.concat([Xtest, Xtrain]).sort_index().equals(X.sort_index())

assert Ytest.shape == Ytrain.shape
assert pd.concat([Ytest, Ytrain]).sort_index().equals(Y.sort_index())
assert Ytest.value_counts().sort_index().equals(Ytrain.value_counts().sort_index())
```

+++ {"nbgrader": {"schema_version": 3, "solution": false, "grade": false, "locked": true, "task": false, "grade_id": "cell-50c7b65a31fd47cb"}}

:::{admonition}

3.  Affichez les images qui serviront à entraîner notre modèle de
    prédiction (*predictive model*):

:::

```{code-cell} ipython3
---
nbgrader:
  grade: false
  grade_id: cell-ad5ca9b40a1f2cd1
  locked: false
  schema_version: 3
  solution: true
  task: false
---
### BEGIN SOLUTION
image_grid(images.iloc[train_index], titles=train_index)
### END SOLUTION
```

+++ {"nbgrader": {"schema_version": 3, "solution": false, "grade": false, "locked": true, "task": false, "grade_id": "cell-031b7382abe186ef"}}

:::{admonition} 

4.  Affichez celles qui permettent de le tester et d'évaluer sa
    performance:

:::

```{code-cell} ipython3
---
nbgrader:
  grade: false
  grade_id: cell-1f3414a9f879a9d1
  locked: false
  schema_version: 3
  solution: true
  task: false
---
### BEGIN SOLUTION
image_grid(images.iloc[test_index], titles=test_index)
### END SOLUTION
```

+++ {"nbgrader": {"schema_version": 3, "solution": false, "grade": false, "locked": true, "task": false, "grade_id": "cell-e44d2840e7481ec1"}}

:::{admonition}

5.  Représentez les images sous forme de nuage de points en fonction
    de leurs attributs:

:::

```{code-cell} ipython3
---
nbgrader:
  grade: true
  grade_id: cell-c7dc96827c21b4b9
  locked: false
  points: 1
  schema_version: 3
  solution: true
  task: false
---
### BEGIN SOLUTION
make_scatter_plot(X, images, train_index, test_index, filter=transparent_background_filter, axis='square')
### END SOLUTION
```

+++ {"nbgrader": {"schema_version": 3, "solution": false, "grade": false, "locked": true, "task": false, "grade_id": "cell-ef6ffea3c9345a6f"}}

### Taux d'erreur

+++ {"nbgrader": {"schema_version": 3, "solution": false, "grade": false, "locked": true, "task": false, "grade_id": "cell-2edc6abcf3a72dd2"}}

Pour mesurer les performances de la classification, nous utiliserons
comme la semaine dernière le taux d'erreur comme métrique, d'une part
sur l'ensemble d'entraînement, d'autre part sur l'ensemble de test.

:::{admonition} Exercice

Implémentez la fonction `error_rate` dans
[utilities.py](utilities.py). Pour vérifier que c'est correctement
fait, nous affichons son code ci-dessous:

:::

```{code-cell} ipython3
---
nbgrader:
  grade: false
  grade_id: cell-baa5e37a60edad22
  locked: true
  schema_version: 3
  solution: false
  task: false
---
show_source(error_rate)
```

+++ {"nbgrader": {"schema_version": 3, "solution": false, "grade": false, "locked": true, "task": false, "grade_id": "cell-2831ca6c9a3bfce5"}}

## Étape 3: [RE]férence (*base line*)

+++ {"nbgrader": {"schema_version": 3, "solution": false, "grade": false, "locked": true, "task": false, "grade_id": "cell-9876b02ba8d2de55"}}

### Classificateur

+++ {"nbgrader": {"grade": false, "grade_id": "cell-5f7be836c3e06143", "locked": true, "schema_version": 3, "solution": false, "task": false}}

:::{admonition} Consignes

- En Semaine 4: faites la suite de cette feuille avec l'algorithme du
  plus proche voisin, comme en Semaine 3.

- En Semaine 5: faites d'abord la feuille sur les
  [classificateurs](5_classificateurs.md) puis faites la suite de
  cette feuille avec votre propre classificateur, en notant au
  préalable votre choix de classificateur ici:

:::

:::{admonition} Exercice

Quel classificateur avez-vous choisit en semaine 5 ? Pourquoi
avez-vous choisis celui-ci ?

:::

+++ {"nbgrader": {"grade": true, "grade_id": "cell-014e08189e3a6014", "locked": false, "points": 2, "schema_version": 3, "solution": true, "task": false}}

BEGIN SOLUTION
  
1-NN

END SOLUTION

+++ {"nbgrader": {"schema_version": 3, "solution": false, "grade": false, "locked": true, "task": false, "grade_id": "cell-f541bcd7f0f3912d"}}

::::{admonition} Exercice

1.  Ci-dessous, définissez puis entraînez votre classificateur sur
    l'ensemble d'entraînement.

    :::{admonition} Indication
     
    Si vous avez besoin de code supplémentaire pour cela, mettez-le dans
    [utilities.py](utilities.py).
     
    :::

::::

```{code-cell} ipython3
---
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
neigh = KNeighborsClassifier(n_neighbors=1)
neigh.fit(Xtrain, Ytrain);
### END SOLUTION
```

+++ {"nbgrader": {"schema_version": 3, "solution": false, "grade": false, "locked": true, "task": false, "grade_id": "cell-991d8893ddaefe2b"}}

:::{admonition}

2.  Calculez les prédictions sur l'ensemble d'entraînement et
    l'ensemble de test, ainsi que les taux d'erreur dans les deux cas:

:::

```{code-cell} ipython3
---
nbgrader:
  grade: false
  grade_id: cell-85205b5012588320
  locked: false
  schema_version: 3
  solution: true
  task: false
---
### BEGIN SOLUTION
Ytrain_predicted = neigh.predict(Xtrain)
Ytest_predicted = neigh.predict(Xtest)
e_tr = error_rate(Ytrain, Ytrain_predicted)
e_te = error_rate(Ytest, Ytest_predicted)
### END SOLUTION
print("Training error:", e_tr)
print("Test error:", e_te)
```

```{code-cell} ipython3
---
nbgrader:
  grade: true
  grade_id: cell-195ba103a7ccc55b
  locked: true
  points: 3
  schema_version: 3
  solution: false
  task: false
---
assert Ytrain_predicted.shape == Ytrain.shape
assert Ytest_predicted.shape == Ytest.shape
assert 0 <= e_tr and e_tr <= 1
assert 0 <= e_te and e_te <= 1
```

+++ {"nbgrader": {"schema_version": 3, "solution": false, "grade": false, "locked": true, "task": false, "grade_id": "cell-139252fc350603b2"}}

Visualisons les prédictions obtenues:

```{code-cell} ipython3
---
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
make_scatter_plot(X, images.apply(transparent_background_filter),
                  train_index, test_index, 
                  predicted_labels=Ytest_predicted, axis='square')
```

+++ {"nbgrader": {"schema_version": 3, "solution": false, "grade": false, "locked": true, "task": false, "grade_id": "cell-b0226451f00b5833"}}

### Interprétation

+++ {"nbgrader": {"grade": false, "grade_id": "cell-b0226451f00b5834", "locked": true, "schema_version": 3, "solution": false, "task": false}}

:::{admonition} Exercice

Quelle est la performance des prédictions pour le jeu d'entraînement
et pour le jeu de test ? Celle-ci vous parait-elle optimate ? Donnez
enfin une interprétation des résultats, en expliquant pourquoi votre
performance est bonne ou pas. Avez vous une première intuition de
comment l'améliorer ?

:::

+++ {"nbgrader": {"grade": true, "grade_id": "cell-3587c106c4f95899", "locked": false, "points": 5, "schema_version": 3, "solution": true, "task": false}}

BEGIN SOLUTION

La prédiction est parfaite sur l'ensemble d'entraînement. Cela
est forcément le cas avec un classificateur par plus proche voisin,
du moment qu'il n'y a pas deux images de classes distinctes ayant
exactement les mêmes attributs.

La prédiction est parfaite aussi sur l'ensemble d'entraînement
que sur l'ensemble de test. Cela est cohérent avec la corrélation
parfaite entre la classe et `correlation_average` que nous avions
observée ci-dessus.

END SOLUTION

+++ {"nbgrader": {"schema_version": 3, "solution": false, "grade": false, "locked": true, "task": false, "grade_id": "cell-5539fbbf5565fb1b"}}

## Étape 4: [BAR]res d'erreur (*error bar*)

+++ {"nbgrader": {"schema_version": 3, "solution": false, "grade": false, "locked": true, "task": false, "grade_id": "cell-5539fbbf5565fb1c"}}

### Barre d'erreur 1-sigma

:::{admonition} Exercice

Comme première estimation de la barre d'erreur, calculez la barre
d'erreur 1-sigma pour le taux d'erreur `e_te`:

:::

```{code-cell} ipython3
---
nbgrader:
  grade: false
  grade_id: cell-40a54824a74c8fdc
  locked: false
  schema_version: 3
  solution: true
  task: false
---
### BEGIN SOLUTION
n_te = len(Ytest)
sigma = np.sqrt(e_te * (1-e_te) / n_te)
### END SOLUTION
print("TEST SET ERROR RATE: {0:.2f}".format(e_te))
print("TEST SET STANDARD ERROR: {0:.2f}".format(sigma))
```

```{code-cell} ipython3
---
nbgrader:
  grade: true
  grade_id: cell-58772f70bb5eccfd
  locked: true
  points: 1
  schema_version: 3
  solution: false
  task: false
---
assert n_te + 5 == 3**2 + len(Ytest) - 2**2
assert round(sigma**2,3) == round((e_te/n_te - e_te**2/n_te),3)
```

+++ {"nbgrader": {"schema_version": 3, "solution": false, "grade": false, "locked": true, "task": false, "grade_id": "cell-209765e9c10f8f32"}}

### Barre d'erreur par validation croisée (Cross-Validation)

Nous calculons maintenant une autre estimation de la barre d'erreur en
répétant l'évaluation de performance pour de multiples partitions
entre ensemble d'entraînement et ensemble de test : on parle de validation croisée répétée.


:::{admonition} Exercice

Complétez le code ci-dessous pour faire de la validation croisée répétée.

:::

```{code-cell} ipython3
---
nbgrader:
  grade: true
  grade_id: cell-9b669928087e60b0
  locked: false
  points: 3
  schema_version: 3
  solution: true
  task: false
---
#Soit n_te le nombre de validations croisées qu'on fait
n_te = 10
# on définit un ensemble de 10 splits de notre jeux de données
SSS = StratifiedShuffleSplit(n_splits=n_te, test_size=0.5, random_state=5)

# Initialisation de l'ensemble des erreurs pour les n_te itérations de validation croisée
# np.zeros crée un tableau rempli de zéros de taille [n_te, 1] 
# (une colonne pour chaque itération)
E = np.zeros([n_te, 1])

# Boucle sur les splits générés par la validation croisée
# enumerate renvoie à la fois l'indice (i) 
#et les indices des échantillons pour le split actuel
for i, (train_index, test_index) in enumerate(SSS.split(X, Y)):
    # Affichage des indices des données utilisées pour l'entraînement et le test
    print("TRAIN:", train_index, "TEST:", test_index)
    
    # Séparation des données d'entraînement et de test selon les indices générés
    Xtrain, Xtest = X.iloc[train_index], X.iloc[test_index]
    Ytrain, Ytest = Y.iloc[train_index], Y.iloc[test_index]
    
    # Entraînement du modèle sur les données d'entraînement
    # La méthode fit permet d'ajuster le modèle aux données
    neigh.fit(Xtrain, Ytrain.ravel()) 

    ###BEGIN SOLUTION
    # Prédiction sur les données d'entraînement et de test
    # predict génère les classes prédites pour les données fournies
    Ytrain_predicted = neigh.predict(Xtrain)
    Ytest_predicted = neigh.predict(Xtest)
    
    # Calcul du taux d'erreur (erreurs relatives) 
    # sur les données d'entraînement et de test
    # error_rate est une fonction définie ailleurs qui calcule cette erreur
    e_tr = error_rate(Ytrain, Ytrain_predicted)  # Taux d'erreur sur l'entraînement
    e_te = error_rate(Ytest, Ytest_predicted)    # Taux d'erreur sur le test
    
    # Affichage des taux d'erreur pour le split actuel
    print("TRAIN ERROR RATE:", e_tr)
    print("TEST ERROR RATE:", e_te)
    
    # Stockage du taux d'erreur du test dans le tableau E
    E[i] = e_te  # Utilisation de l'indice i pour remplir E directement
    ###END SOLUTION

# Calcul de la moyenne des erreurs sur tous les splits
# np.mean calcule la moyenne des valeurs dans un tableau
e_te_ave = np.mean(E)

# Affichage de la moyenne des taux d'erreur (arrondie à 2 chiffres après la virgule)
print("\n\nCV ERROR RATE: {0:.2f}".format(e_te_ave))

# Calcul de l'écart-type des taux d'erreur
# np.std calcule la dispersion des valeurs autour de la moyenne
print("CV STANDARD DEVIATION: {0:.2f}".format(np.std(E)))

# Calcul de l'erreur standard sur l'ensemble de test
# np.sqrt calcule la racine carrée
sigma = np.sqrt(e_te_ave * (1 - e_te_ave) / n_te)

# Affichage de l'erreur standard sur l'ensemble de test
print("TEST SET STANDARD ERROR (for comparison): {0:.2f}".format(sigma))
```

+++ {"nbgrader": {"schema_version": 3, "solution": false, "grade": false, "locked": true, "task": false, "grade_id": "cell-df1f1b0b05e548d4"}}

### Conclusion

+++ {"nbgrader": {"schema_version": 3, "solution": false, "grade": false, "locked": true, "task": false, "grade_id": "cell-df1f1b0b05e548d6"}}

:::{admonition} Exercice

Faites ci-dessous une synthèse des performances obtenues, tout d'abord
avec votre référence (*baseline*), puis avec les variantes que vous
aurez explorées en changeant d'attributs et de classificateur. Vous
pouvez par exemple présenter votre réponse sous forme d'un tableau.
Puis vous commenterez sur la difficulté du problème ainsi que les
pistes possibles pour obtenir de meilleures performances ou pour
généraliser le problème.

:::

+++ {"nbgrader": {"schema_version": 3, "solution": true, "grade": true, "locked": false, "task": false, "points": 5, "grade_id": "cell-8676a3839d9b5559"}}

BEGIN SOLUTION

Comme attendu avec le classificateur du plus proche
voisin, la performance est toujours parfaite sur
l'ensemble d'entraînement.

On observe qu'avec certains ensemble de test, il peut
tout de même y avoir des erreurs, même avec un des
attributs qui discrimine parfaitement. Cela est dû
à l'existence de d'images de poule et de canard
proches l'une de l'autre. On verra plus tard ce semestre
que nous sommes dans une situation de *surapprentissage*.

En général, sur nos images simples, la forme de l'animal
est très discriminante, et cette forme est bien encodée par
la forme moyenne. Cela rend le problème facile. Mais
il faudrait remplacer le classificateur par plus proche
voisin par un classificateur basé uniquement sur l'attribut
`correlation_average`. Sur ce jeu de donnée bien calibré,
la performance devrait alors être parfaite.

END SOLUTION

+++ {"nbgrader": {"schema_version": 3, "solution": false, "grade": false, "locked": true, "task": false, "grade_id": "cell-df1f1b0b05e548d5"}}

:::{admonition} Exercice

Complétez votre [rapport](index.md).

:::
