Le processus de scan
====================

.. contents::

dupeGuru propose 3 méthodes de scan de base : :ref:`worded-scan`, :ref:`contents-scan` et
:ref:`blocs d'image <picture-blocks-scan>`. Les deux premiers types sont destinés aux modes Standard
et Musique, le dernier au mode Image. Le processus de scan se configure dans le
:doc:`panneau des préférences <preferences>`.

.. _worded-scan:

Scans par mots
--------------

Les scans par mots extraient une chaîne de caractères de chaque fichier et la découpent en mots. La
chaîne peut provenir de deux sources différentes : **Nom de fichier** ou **Tags** (mode Musique
uniquement).

Lorsque notre source est constituée de tags musicaux, nous devons choisir quels tags utiliser. Si,
par exemple, nous choisissons d'analyser les tags *artiste* et *titre*, nous obtenons des chaînes
comme « The White Stripes - Seven Nation Army ».

Les mots sont séparés par les espaces, toute la ponctuation est supprimée (certains signes sont
remplacés par des espaces, d'autres par rien) et tous les mots sont mis en minuscules. Par exemple,
la chaîne « This guy's song(remix) » donne *this*, *guys*, *song* et *remix*.

Une fois cela fait, le scan proprement dit commence. Trouver des doublons consiste simplement à
déterminer combien de mots deux chaînes données ont en commun. Si le
:ref:`seuil du filtre <filter-hardness>` est, par exemple, de ``80``, cela signifie que 80 % des mots
de deux chaînes doivent correspondre. Pour déterminer le pourcentage de correspondance, dupeGuru
compte d'abord le nombre total de mots dans **les deux** chaînes, puis compte le nombre de mots qui
correspondent (chaque mot correspondant compte pour 2), et divise enfin le nombre de mots
correspondants par le nombre total de mots. Si le résultat est supérieur ou égal au seuil du filtre,
nous avons une correspondance de doublons. Par exemple, « a b c d » et « c d e » ont un pourcentage
de correspondance de 57 (4 mots correspondants, 7 mots au total).

Champs
^^^^^^

Les noms de fichiers des chansons comportent souvent plusieurs parties distinctes, ce qui peut poser
problème. Prenons par exemple ces deux chansons : « Dolly Parton - I Will Always Love You » et
« Whitney Houston - I Will Always Love You ». Ce n'est clairement pas la même chanson (elles sont
d'artistes différents), mais elles ont tout de même un score de correspondance de 71 % ! Cela
signifie qu'avec une méthode de scan naïve, ces chansons apparaîtraient comme un faux positif dès que
nous voudrions creuser un peu plus notre chasse aux doublons en abaissant légèrement le seuil.

C'est pourquoi nous avons le concept de « Champs ». Les champs sont séparés par des tirets
(``-``). Lorsque le type de scan « Nom de fichier - Champs » est choisi, chaque champ est comparé
séparément. Notre score final de correspondance sera simplement le plus bas de tous les champs. Dans
notre exemple, le titre correspond à 100 %, mais l'artiste à 0 %, ce qui donne un score final de 0.

Parfois, notre façon de nommer les chansons n'est pas totalement homogène, ce qui signifie que nous
pouvons nous retrouver avec « The White Stripes - Seven Nation Army » et « Seven Nation Army - The
White Stripes ». C'est pourquoi nous avons le type de scan « Nom de fichier - Champs (sans ordre) ».
Avec ce type de scan, tous les champs sont comparés entre eux et le score le plus élevé est conservé.
Le score final de correspondance est alors le plus bas de ces scores. Dans notre cas, le score final
est de 100.

Remarque : chaque champ n'est utilisé qu'une fois. Ainsi, « The White Stripes - The White Stripes »
et « The White Stripes - Seven Nation Army » ont un score de correspondance de 0, car le second
« The White Stripes » ne peut pas être comparé au premier champ de l'autre nom, celui-ci ayant déjà
été « consommé » par le premier champ. Notre score final serait de 0.

La méthode de scan *Tags* fonctionne toujours « par champs ». En choisissant cette méthode de scan,
nous choisissons aussi quels tags seront comparés, chacun constituant un champ.

.. _word-weighting:

Proportionnalité des mots
^^^^^^^^^^^^^^^^^^^^^^^^^

Lorsqu'elle est activée, cette option modifie légèrement le calcul du pourcentage de correspondance
en donnant plus de poids aux mots plus longs. Avec la proportionnalité des mots, au lieu de valoir 1
dans le décompte des doublons et dans le nombre total de mots, chaque mot a une valeur égale à son
nombre de caractères. Avec la proportionnalité des mots, « ab cde fghi » et « ab cde fghij »
auraient un pourcentage de correspondance de 53 % (19 caractères au total, 10 caractères
correspondants (4 pour « ab » et 6 pour « cde »)).

.. _similarity-matching:

Correspondance des mots similaires
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Lorsqu'elle est activée, cette option fait compter les mots similaires comme des correspondances.
Par exemple, « The White Stripes » et « The White Stripe » auraient un score de correspondance de
100 au lieu de 66 avec cette option activée.

Deux mots sont considérés comme similaires s'ils peuvent être rendus identiques avec seulement
quelques opérations d'édition (supprimer une lettre, en ajouter une, etc.). Le procédé utilisé
ressemble à la `distance de Levenshtein`_. Pour les plus techniques, la fonction réellement utilisée
est `get_close_matches`_ de Python avec un seuil de ``0.8``.

**Attention :** utilisez cette option avec prudence. Vous obtiendrez probablement beaucoup de faux
positifs dans vos résultats en l'activant. Cependant, elle vous aidera à trouver des doublons que
vous n'auriez pas trouvés autrement. Le scan est également nettement plus lent avec cette option
activée.

.. _contents-scan:

Scans par contenu
-----------------

Les scans par contenu sont beaucoup plus simples que les scans par mots. Nous lisons les fichiers et
si le contenu est exactement le même, nous considérons que les deux fichiers sont des doublons.

C'est, bien sûr, nettement plus long que de comparer des noms de fichiers et, pour éviter de lire
inutilement le contenu entier des fichiers, nous commençons par regarder la taille des fichiers.
Après avoir regroupé nos fichiers par taille, nous écartons chaque fichier qui est seul dans son
groupe. Nous lisons ensuite le contenu des fichiers restants.

Des empreintes xxhash sont utilisées pour comparer les contenus. xxhash n'est pas
une fonction de hachage cryptographique et elle est donc vulnérable aux collisions
fabriquées de manière malveillante. Un attaquant devrait générer un faux fichier de
même taille et de même empreinte qu'un fichier original, vous amener à installer les deux,
et dupeGuru confondrait alors les deux fichiers, et vous pourriez supprimer
l'original en pensant que le faux est un doublon. Ce
scénario est très peu probable.

La préférence :ref:`seuil du filtre <filter-hardness>` est ignorée pour ce scan.

Dossiers
^^^^^^^^

Il s'agit d'un type particulier de scan par contenu. Il fonctionne comme un scan par contenu normal,
mais au lieu de chercher des fichiers en double, il cherche des dossiers en double.
Un dossier est un doublon d'un autre si tous les fichiers qu'il contient ont le même
contenu que les fichiers de l'autre dossier.

Ce scan est, bien sûr, récursif et les sous-dossiers sont vérifiés. dupeGuru ne garde que les plus
gros poissons. Par conséquent, si deux dossiers considérés comme correspondants contiennent des
sous-dossiers, ces sous-dossiers ne seront pas inclus dans les résultats finaux.

Dans ce mode, nous obtenons comme résultats des dossiers plutôt que des fichiers.

.. _picture-blocks-scan:

Blocs d'image
-------------

Le mode Image de dupeGuru se distingue de ses deux compagnons. Ses types de scan sont complètement
différents. Le premier est son scan « Contenu », un nom un peu trop générique, d'où celui que nous
utilisons ici : « blocs d'image ».

Nous commençons par ouvrir chaque image en mode bitmap RVB, puis nous la découpons en « blocs ». Nous
créons une grille de 15x15 et calculons la couleur moyenne de chaque case de la grille. C'est la phase
d'« analyse des images ». Elle prend beaucoup de temps et le résultat est mis en cache dans une base
de données (le « cache des images »).

Une fois cela fait, nous pouvons commencer à les comparer. Chaque case de la grille (une couleur
moyenne) est comparée à la case correspondante de l'autre image et une différence de couleur est
calculée (il s'agit simplement de la somme des différences de R, V et B de chaque côté). Toutes ces
sommes sont additionnées pour donner un « score » final.

Si ce score est inférieur ou égal à ``100 - seuil``, nous avons une correspondance.

Un seuil de 100 ajoute une contrainte supplémentaire : les images doivent être exactement identiques
(il est possible, à cause du calcul des moyennes, que la comparaison des cases donne ``0`` pour des
images qui ne sont pas exactement identiques, mais puisque « 100 % » suggère « exactement
identiques », nous écartons ces cas). Si vous voulez obtenir des images très, très similaires tout en
tolérant de légères différences, choisissez 99 %.

Cette seconde partie du scan sollicite fortement le processeur et peut prendre pas mal de temps.
Cette tâche a été conçue pour tirer parti des processeurs multicœurs et a été optimisée du mieux que
j'ai pu, mais le fait est qu'en raison du caractère approximatif de la tâche, nous devons quand même
comparer chaque image à toutes les autres, ce qui rend l'algorithme quadratique (si ``N`` est le
nombre d'images à comparer, le nombre de comparaisons à effectuer est ``N*N``).

Cet algorithme est très naïf, mais en pratique, il fonctionne plutôt bien. Si vous maîtrisez un
meilleur algorithme et voulez améliorer dupeGuru, n'hésitez surtout pas à me le faire savoir !

Date EXIF
---------

Celui-ci est simple. Nous lisons les informations EXIF de chaque image et en extrayons le tag
``DateTimeOriginal``. Si le tag est identique pour deux images, elles sont considérées comme des
doublons.

**Attention :** les images modifiées conservent souvent la même date EXIF ; méfiez-vous donc des
faux positifs lorsque vous utilisez ce type de scan.

.. _distance de Levenshtein: http://en.wikipedia.org/wiki/Levenshtein_distance
.. _get_close_matches: http://docs.python.org/3/library/difflib.html#difflib.get_close_matches
