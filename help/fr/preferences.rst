Préférences
===========

**Proportionalité des mots :**
    Voir :ref:`word-weighting`.

**Comparer les mots similaires :**
    Voir :ref:`similarity-matching`.

**Comparer les fichiers de différents types :**
    Si vous cochez cette case, les groupes de doublons peuvent contenir des fichiers ayant des extensions différentes. Si
    vous ne la cochez pas, eh bien, ils ne le peuvent pas !

**Utiliser les expressions régulières pour les filtres :**
    Si vous cochez cette case, la fonction de filtrage traitera votre requête de filtre comme une
    **expression régulière**. Les expliquer dépasse le cadre de ce document. Un bon point de départ pour
    les apprendre est `regular-expressions.info`_.

**Effacer les dossiers vides après une suppression ou un déplacement :**
    Quand cette option est activée, les dossiers sont supprimés après la suppression ou le déplacement d'un fichier si le dossier
    est vide.

**Ignorer les fichiers plus petits que :**
    Quand cette option est activée, les fichiers plus petits que la limite sont ignorés.

**Ignorer les fichiers plus gros que :**
    Quand cette option est activée, les fichiers plus gros que la limite sont ignorés.

**Hacher partiellement les fichiers plus gros que :**
    Utilisé uniquement par les types de scan **Contenu** et **Dossiers**. Les fichiers plus gros que cette taille sont d'abord
    comparés par des échantillons prélevés à quelques endroits du fichier, de sorte que les fichiers qui y diffèrent ne sont jamais
    lus en entier. Cela fait gagner du temps sur les gros fichiers de même taille. Les fichiers dont les échantillons correspondent sont tout de même
    comparés en entier.

**Ignorer doublons avec un lien en dur vers le même fichier :**
    Si cette option est activée, dupeGuru vérifiera si les doublons font référence au même
    `inode`_. Si c'est le cas, ils ne seront pas considérés comme des doublons. (Uniquement pour OS X et Linux)

**Copie et déplacements de fichiers :**
    Détermine le comportement des opérations Copier et Déplacer (dans le menu Actions).

* **Directement à la destination :** Tous les fichiers sont envoyés directement dans la destination choisie, sans
  chercher du tout à recréer le chemin d'origine.
* **Re-créer chemins relatifs :** Le chemin du fichier d'origine est recréé dans le dossier de destination jusqu'à
  la sélection racine dans le panneau Dossiers. Par exemple, si vous avez ajouté
  ``/Users/foobar/SomeFolder`` à votre panneau Dossiers et que vous déplacez
  ``/Users/foobar/SomeFolder/SubFolder/SomeFile.ext`` vers la destination
  ``/Users/foobar/MyDestination``, la destination finale du fichier sera
  ``/Users/foobar/MyDestination/SubFolder`` (``SomeFolder`` a été retiré du chemin d'origine dans
  la destination finale).
* **Re-créer chemins absolus :** Le chemin du fichier d'origine est recréé dans le dossier de destination dans
  son intégralité. Par exemple, si vous déplacez ``/Users/foobar/SomeFolder/SubFolder/SomeFile.ext`` vers la
  destination ``/Users/foobar/MyDestination``, la destination finale du fichier sera
  ``/Users/foobar/MyDestination/Users/foobar/SomeFolder/SubFolder``.

Dans tous les cas, dupeGuru gère proprement les conflits de noms en ajoutant un numéro devant le nom du fichier
de destination si ce nom existe déjà dans la destination.

**Commande personnalisée :**
    Cette préférence détermine la commande qui sera invoquée par l'action « Invoquer une commande personnalisée ».
    Vous pouvez invoquer n'importe quelle application externe par cette action. Cela peut être utile si,
    par exemple, vous avez installé une bonne application de comparaison de fichiers.

Le format de la commande est le même que ce que vous écririez en ligne de commande, sauf qu'il y
a 2 marqueurs : **%d** et **%r**. Ces marqueurs seront remplacés par le chemin du
doublon sélectionné (%d) et le chemin du fichier de référence du doublon sélectionné (%r).

Si le chemin de votre exécutable contient des espaces, vous devez l'entourer de guillemets "". Vous
devez aussi entourer les marqueurs de guillemets, car il est très probable que les chemins des doublons et des références
contiennent des espaces. Voici un exemple de commande personnalisée ::

    "C:\Program Files\SuperDiffProg\SuperDiffProg.exe" "%d" "%r"

.. _filter-hardness:

**Seuil du filtre :**
    Le seuil à atteindre pour que deux fichiers soient considérés comme des doublons. Une valeur plus basse signifie plus de
    doublons. La signification du seuil dépend du type de scan (voir :doc:`scan`).
    Ne fonctionne que pour les scans :ref:`par mots <worded-scan>` et :ref:`par blocs d'images <picture-blocks-scan>`.

**Tags à scanner :**
    Avec le type de scan **Tags**, vous pouvez choisir les tags qui seront utilisés pour la comparaison.

**Comparer les images de tailles différentes :**
    Si vous cochez cette case, des images de dimensions différentes pourront se trouver dans le même
    groupe de doublons.

**Associer des images de différentes rotations :**
    Si vous cochez cette case, des images ayant des rotations différentes pourront se trouver dans le même
    groupe de doublons.

**Vitesse de scan :**
    Ceci contrôle à quel point les images sont pré-réduites avant d'être comparées.

* **Précis (lent) :** aucune pré-réduction, traite les images en pleine résolution
* **Équilibré (recommandé) :** pré-réduction à 450px — bon compromis précision/vitesse
* **Turbo :** pré-réduction à 150px — le plus rapide, adapté aux grandes collections

Raccourcis clavier
------------------

**Voir-->Raccourcis clavier...** liste chaque action avec son raccourci et son raccourci par défaut. Cliquez sur
un raccourci et appuyez sur les touches pour donner un autre raccourci à l'action ; **Effacer la sélection** laisse
l'action sélectionnée sans raccourci, et **Tout réinitialiser par défaut** rétablit tous les raccourcis par défaut. dupeGuru
refuse deux actions ayant le même raccourci, et retient les modifications pour la fois suivante.

.. _inode: http://en.wikipedia.org/wiki/Inode
.. _regular-expressions.info: http://www.regular-expressions.info
