Préférences
===========

**Tags à scanner :**
    Lorsque vous utilisez le type de scan **Tags**, vous pouvez sélectionner les tags qui seront
    utilisés pour la comparaison.

**Proportionnalité des mots :**
    Voir :ref:`word-weighting`.

**Comparer les mots similaires :**
    Voir :ref:`similarity-matching`.

**Comparer les images de tailles différentes :**
    Si vous cochez cette case, des images de dimensions différentes pourront se trouver dans le même
    groupe de doublons.

**Associer des images de différentes rotations :**
    Si vous cochez cette case, des images ayant des rotations différentes pourront se trouver dans le
    même groupe de doublons.

.. _filter-hardness:

**Seuil du filtre :**
    Le seuil à atteindre pour que deux fichiers soient considérés comme des doublons. Une valeur plus
    basse signifie plus de doublons. La signification du seuil dépend du type de scan (voir
    :doc:`scan`). Ne fonctionne que pour les scans :ref:`par mots <worded-scan>` et par
    :ref:`blocs d'image <picture-blocks-scan>`.

**Comparer les fichiers de différents types :**
    Si vous cochez cette case, les groupes de doublons pourront contenir des fichiers ayant des
    extensions différentes. Si vous ne la cochez pas, eh bien, ils ne le pourront pas !

**Ignorer doublons avec un lien en dur vers le même fichier :**
    Si cette option est activée, dupeGuru vérifie si les doublons font référence au même `inode`_.
    Si c'est le cas, ils ne seront pas considérés comme des doublons. (Uniquement pour OS X et Linux)

**Utiliser les expressions régulières pour les filtres :**
    Si vous cochez cette case, la fonction de filtrage traitera votre requête de filtre comme une
    **expression régulière**. Les expliquer dépasse le cadre de ce document. Un bon point de départ
    pour les apprendre est `regular-expressions.info`_.

**Effacer les dossiers vides après une suppression ou un déplacement :**
    Lorsque cette option est activée, les dossiers sont supprimés après qu'un fichier a été supprimé
    ou déplacé et que le dossier est vide.

**Hacher partiellement les fichiers plus gros que :**
    Utilisé uniquement par les types de scan **Contenu** et **Dossiers**. Les fichiers plus gros que
    cette taille sont d'abord comparés à l'aide d'échantillons prélevés à quelques endroits, de sorte
    que les fichiers qui diffèrent à ces endroits ne sont jamais lus en entier. Cela fait gagner du
    temps sur les gros fichiers de même taille. Les fichiers dont les échantillons correspondent sont
    tout de même comparés en entier.

**Copie et déplacements de fichiers :**
    Détermine le comportement des opérations Copier et Déplacer (dans le menu Actions).

* **Directement à la destination :** Tous les fichiers sont envoyés directement dans la destination
  sélectionnée, sans aucune tentative de recréer le chemin source.
* **Re-créer chemins relatifs :** Le chemin du fichier source est recréé dans le dossier de
  destination jusqu'à la sélection racine du panneau des dossiers. Par exemple, si vous avez ajouté
  ``/Users/foobar/SomeFolder`` à votre panneau des dossiers et que vous déplacez
  ``/Users/foobar/SomeFolder/SubFolder/SomeFile.ext`` vers la destination
  ``/Users/foobar/MyDestination``, la destination finale du fichier sera
  ``/Users/foobar/MyDestination/SubFolder`` (``SomeFolder`` a été retiré du chemin source dans la
  destination finale).
* **Re-créer chemins absolus :** Le chemin du fichier source est recréé intégralement dans le
  dossier de destination. Par exemple, si vous déplacez
  ``/Users/foobar/SomeFolder/SubFolder/SomeFile.ext`` vers la destination
  ``/Users/foobar/MyDestination``, la destination finale du fichier sera
  ``/Users/foobar/MyDestination/Users/foobar/SomeFolder/SubFolder``.

Dans tous les cas, dupeGuru gère proprement les conflits de noms en ajoutant un numéro devant le nom
du fichier de destination si ce nom existe déjà dans la destination.

**Commande personnalisée :**
    Cette préférence détermine la commande qui sera exécutée par l'action « Invoquer une commande
    personnalisée ». Vous pouvez lancer n'importe quelle application externe grâce à cette action.
    Cela peut être utile si, par exemple, vous avez installé une bonne application de comparaison.

Le format de la commande est le même que ce que vous écririez en ligne de commande, à ceci près
qu'il existe 2 paramètres substituables : **%d** et **%r**. Ils seront remplacés par le chemin du
doublon sélectionné (%d) et par le chemin du fichier de référence du doublon sélectionné (%r).

Si le chemin de votre exécutable contient des espaces, vous devez l'entourer de guillemets "". Vous
devriez aussi entourer les paramètres de guillemets, car il est très possible que les chemins des
doublons et des références contiennent des espaces. Voici un exemple de commande personnalisée ::

    "C:\Program Files\SuperDiffProg\SuperDiffProg.exe" "%d" "%r"

Raccourcis clavier
------------------

**Voir-->Raccourcis clavier...** liste chaque action avec son raccourci et son raccourci par défaut.
Cliquez sur un raccourci et appuyez sur les touches pour en attribuer un autre à l'action ;
**Effacer la sélection** laisse l'action sélectionnée sans raccourci, et **Tout réinitialiser par
défaut** rétablit tous les raccourcis par défaut. dupeGuru refuse que deux actions aient le même
raccourci et mémorise les modifications pour la fois suivante.

.. _inode: http://en.wikipedia.org/wiki/Inode
.. _regular-expressions.info: http://www.regular-expressions.info
