Le processus de scan
====================

.. contents::

dupeGuru a 3 façons de base de scanner : :ref:`worded-scan`, :ref:`contents-scan` et
:ref:`par blocs d'images <picture-blocks-scan>`. Les deux premiers types sont destinés aux modes Standard et Musique,
le dernier au mode Image. Le processus de scan se configure via le
:doc:`panneau des préférences <preferences>`.

.. _worded-scan:

Scans par mots
--------------

Les scans par mots extraient une chaîne de chaque fichier et la découpent en mots. La chaîne peut provenir de deux
sources différentes : **Nom de fichier** ou **Tags** (mode Musique uniquement).

Quand notre source est constituée de tags musicaux, nous devons choisir quels tags utiliser. Si, par exemple, nous choisissons
d'analyser les tags *artiste* et *titre*, nous obtiendrons des chaînes comme
« The White Stripes - Seven Nation Army ».

Les mots sont séparés par les espaces, toute la ponctuation est retirée (certains signes sont remplacés par des espaces, d'autres
par rien) et tous les mots sont mis en minuscules. Par exemple, la chaîne « This guy's song(remix) » donne
*this*, *guys*, *song* et *remix*.

Pour que les scans restent rapides, un mot présent dans 50 fichiers ou plus ne sert pas à trouver
quels fichiers comparer, sauf si tous les mots d'un fichier sont aussi courants. C'est pourquoi «
untitled document copy » n'est pas comparé à des milliers de fichiers « untitled document ». Les
fichiers comparés comptent toujours tous leurs mots dans le pourcentage de correspondance décrit
ci-dessous.

Une fois cela fait, le scan proprement dit commence. Trouver des doublons consiste seulement à trouver combien
de mots deux chaînes données ont en commun. Si le :ref:`seuil du filtre <filter-hardness>` est,
par exemple, de ``80``, cela signifie que 80 % des mots de deux chaînes doivent correspondre. Pour déterminer le
pourcentage de correspondance, dupeGuru compte d'abord le nombre total de mots dans **les deux** chaînes, puis compte
le nombre de mots correspondants (chaque mot correspondant compte pour 2), puis divise le nombre de mots
correspondants par le nombre total de mots. Si le résultat est supérieur ou égal au seuil du filtre,
nous avons un doublon. Par exemple, « a b c d » et « c d e » ont un pourcentage de correspondance de 57
(4 mots correspondants, 7 mots au total).

Champs
^^^^^^

Les noms de fichiers de chansons comportent souvent plusieurs parties distinctes, ce qui peut poser problème. Prenons par exemple
ces deux chansons : « Dolly Parton - I Will Always Love You » et
« Whitney Houston - I Will Always Love You ». Ce n'est clairement pas la même chanson (elles sont de
différents artistes), mais elles ont tout de même un score de correspondance de 71 % ! Cela signifie qu'avec une méthode de scan
naïve, nous obtiendrions ces chansons comme un faux positif dès que nous voudrions creuser un peu plus
notre chasse aux doublons en abaissant un peu le seuil.

C'est pourquoi nous avons le concept de « Champs ». Les champs sont séparés par des tirets (``-``). Quand le
type de scan « Nom de fichier - Champs » est choisi, chaque champ est comparé séparément. Notre score final
sera simplement le plus bas de tous les champs. Dans notre exemple, le titre correspond à 100 %, mais
l'artiste à 0 %, ce qui donne un score final de 0.

Parfois, notre façon de nommer les fichiers de chansons n'est pas complètement homogène, ce qui signifie que nous pouvons nous retrouver avec
« The White Stripes - Seven Nation Army » et « Seven Nation Army - The White Stripes ». C'est pourquoi
nous avons le type de scan « Nom de fichier - Champs (sans ordre) ». Avec ce type de scan, tous les champs sont comparés
entre eux, et le score le plus élevé est conservé. Ensuite, le score final est le plus bas de tous.
Dans notre cas, le score final est de 100.

Note : chaque champ n'est utilisé qu'une fois. Ainsi, « The White Stripes - The White Stripes » et
« The White Stripes - Seven Nation Army » ont un score de 0, car le second
« The White Stripes » ne peut pas être comparé au premier champ de l'autre nom, celui-ci ayant déjà
été « utilisé » par le premier champ. Notre score final serait 0.

La méthode de scan *Tags* fonctionne toujours « par champs ». En choisissant cette méthode de scan, nous choisissons aussi quels
tags seront comparés, chacun constituant un champ.

.. _word-weighting:

Proportionalité des mots
^^^^^^^^^^^^^^^^^^^^^^^^

Quand elle est activée, cette option modifie légèrement le calcul du pourcentage de correspondance en donnant plus de poids aux
mots plus longs. Avec la proportionalité des mots, au lieu de valoir 1 dans le nombre de mots correspondants et dans
le nombre total de mots, chaque mot a une valeur égale à son nombre de caractères. Avec la proportionalité
des mots, « ab cde fghi » et « ab cde fghij » auraient un pourcentage de correspondance de 53 % (19 caractères
au total, 10 caractères correspondants (4 pour « ab » et 6 pour « cde »)).

.. _similarity-matching:

Correspondance des mots similaires
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Quand elle est activée, les mots similaires sont comptés comme correspondants. Par exemple, « The White Stripes » et
« The White Stripe » auraient un score de 100 au lieu de 66 avec cette option activée.

Deux mots sont considérés comme similaires s'ils peuvent être rendus identiques avec seulement quelques modifications (retirer
une lettre, en ajouter une, etc.). Le procédé utilisé ressemble à la
`distance de Levenshtein`_. Pour les esprits techniques, la fonction réellement utilisée est
`get_close_matches`_ de Python, avec un seuil de ``0.8``.

**Attention :** utilisez cette option avec prudence. Il est probable que vous obteniez beaucoup de faux positifs
dans vos résultats en l'activant. Cependant, elle vous aidera à trouver des doublons que vous n'auriez
pas trouvés autrement. Le scan est aussi nettement plus lent quand cette option est activée.

.. _contents-scan:

Scans par contenu
-----------------

Les scans par contenu sont bien plus simples que les scans par mots. Nous lisons les fichiers et si leur contenu est exactement le
même, nous considérons les deux fichiers comme des doublons.

C'est, bien sûr, nettement plus long que de comparer des noms de fichiers et, pour éviter de lire inutilement le contenu entier
des fichiers, nous commençons par regarder la taille des fichiers. Après avoir regroupé nos fichiers par taille, nous écartons
chaque fichier qui est seul dans son groupe. Ensuite, nous lisons le contenu des fichiers restants.

Des empreintes xxhash sont utilisées pour comparer les contenus. xxhash n'est pas un
hachage cryptographique et est donc vulnérable aux collisions fabriquées
de façon malveillante. L'attaquant devrait générer un faux fichier ayant la
même taille et la même empreinte qu'un fichier original, vous amener à les installer tous les deux,
et dupeGuru confondrait alors les deux fichiers et vous supprimeriez peut-être
l'original en pensant que le faux est un doublon. Ce
scénario est très peu probable.

Les empreintes sont conservées dans un cache des empreintes et réutilisées tant que la taille et la
date de modification d'un fichier ne changent pas ; seul le premier scan d'un dossier lit donc ses
fichiers en entier. **Fichier-->Vider le cache** le vide, ainsi que le cache des images.

Les fichiers vides correspondent tous entre eux sans être lus, quand **Ignorer les fichiers plus
petits que** est désactivé (il est activé par défaut).

Les fichiers illisibles ne correspondent jamais, et sont listés dans le journal de débogage.

La préférence :ref:`seuil du filtre <filter-hardness>` est ignorée pour ce scan.

.. _folders-scan:

Dossiers
^^^^^^^^

C'est un type de scan par contenu particulier. Il fonctionne comme un scan par contenu normal, mais
au lieu de chercher des fichiers en double, il cherche des dossiers en double.
Un dossier est un doublon d'un autre si tous les fichiers qu'il contient ont le même
contenu que les fichiers de l'autre dossier. Les liens présents dans les dossiers, comme les liens
symboliques, doivent aussi avoir les mêmes noms et mener aux mêmes endroits.

Ce scan est, bien sûr, récursif et les sous-dossiers sont vérifiés. dupeGuru ne garde que les plus gros
poissons. Par conséquent, si deux dossiers considérés comme correspondants contiennent des sous-dossiers, ces
sous-dossiers ne seront pas inclus dans les résultats finaux.

Si vous ajoutez à la liste des dossiers à la fois un dossier et un lien vers lui, le dossier n'est listé
qu'une seule fois ; il n'est donc jamais un doublon de lui-même. Voir :doc:`folders` pour en savoir plus sur les liens.

Avec ce mode, nous obtenons des dossiers comme résultats au lieu de fichiers.

.. _picture-blocks-scan:

Blocs d'images
--------------

Le mode Image de dupeGuru se distingue de ses deux amis. Ses types de scan sont complètement différents.
Le premier est son scan « Contenu », un nom un peu trop générique, d'où le nom que nous utilisons ici :
« Blocs d'images ».

Nous commençons par ouvrir chaque image en mode bitmap RVB, puis nous « découpons » l'image « en blocs ». Nous créons une
grille de 15x15 et calculons la couleur moyenne de chaque case de la grille. C'est la phase d'« analyse des images ».
Elle prend beaucoup de temps et le résultat est mis en cache dans une base de données (le « cache des images »).

Une fois cela fait, nous pouvons commencer à les comparer. Chaque case de la grille (une couleur moyenne) est
comparée à la case correspondante de l'autre image et une différence de couleur est calculée (c'est simplement
la somme des différences de R, V et B de chaque côté). Toutes ces sommes sont additionnées pour obtenir un « score » final.

Si ce score est inférieur ou égal à ``100 - threshold``, nous avons une correspondance.

Un seuil de 100 ajoute la contrainte supplémentaire que les images doivent être exactement identiques (il est
possible, à cause de la moyenne, que la comparaison des cases donne ``0`` pour des images qui ne sont pas exactement
identiques, mais comme « 100 % » suggère « exactement identique », nous écartons ces cas). Si vous voulez
obtenir des images très, très similaires tout en tolérant de légères différences, choisissez 99 %.

Cette seconde partie du scan sollicite beaucoup le processeur et peut prendre pas mal de temps. Cette tâche a été
conçue pour tirer parti des processeurs multicœurs et a été optimisée du mieux que j'ai pu, mais
le fait est qu'à cause de la nature approximative de la tâche, nous devons quand même comparer chaque image
à toutes les autres, ce qui rend l'algorithme quadratique (si ``N`` est le nombre d'images à comparer, le
nombre de comparaisons à effectuer est ``N*N``).

Seules les images qui peuvent correspondre sont toutefois comparées. Les images sont réparties en
ensembles selon leurs dimensions, sauf si « Comparer les images de tailles différentes » est activé
; avec « Associer des images de différentes rotations » activé, une image et sa rotation sont dans
le même ensemble. Dans un ensemble, deux images dont les couleurs globales sont trop éloignées pour
atteindre le seuil ne sont jamais comparées. Cela rend les scans de grandes collections beaucoup
plus rapides.

dupeGuru lit les images JPEG, PNG, GIF, BMP, TIFF et WebP. Il lit aussi les images HEIC, HEIF, AVIF,
JPEG XL, JPEG 2000, Photoshop (``.psd``) et les fichiers bruts d'appareils photo (RAW, comme
``.cr2``, ``.cr3``, ``.nef``, ``.arw`` et ``.dng``) quand les plugins Qt correspondants sont
installés. Sous Linux, ils se trouvent dans le paquet des formats d'image de KDE :
``kf6-kimageformats`` sous Fedora, ``kimageformat6-plugins`` sous Debian et Ubuntu, et
``kimageformats`` sous Arch Linux. Sans le plugin d'un format, les images de ce format sont laissées
hors du scan.

Une image RAW et l'image JPEG prise en même temps peuvent correspondre ou non, car l'appareil traite
ses images JPEG à sa façon. Pour garder les deux, désactivez « Comparer les fichiers de différents
types ».

Date EXIF
---------

Celui-ci est simple. Nous lisons les informations EXIF de chaque image et en extrayons le tag ``DateTimeOriginal``.
Si ce tag est le même pour deux images, elles sont considérées comme des doublons.

**Attention :** les images modifiées conservent souvent la même date EXIF ; méfiez-vous donc des faux positifs
quand vous utilisez ce type de scan.

La date ne compte que les secondes entières, donc des photos prises en rafale dans la même seconde
correspondent entre elles.

Un appareil dont l'horloge n'a jamais été réglée donne à toutes ses photos la même date par défaut.

Les images dont la date n'est faite que de zéros (0000:00:00 00:00:00) ne correspondent jamais.

Les images doivent aussi avoir les mêmes dimensions, sauf si « Comparer les images de tailles
différentes » est activé.

.. _distance de Levenshtein: http://en.wikipedia.org/wiki/Levenshtein_distance
.. _get_close_matches: http://docs.python.org/3/library/difflib.html#difflib.get_close_matches
