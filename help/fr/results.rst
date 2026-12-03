Résultats
=========

.. contents::

Lorsque dupeGuru a terminé la recherche de doublons, il affiche ses résultats sous la forme d'une liste de groupes de doublons.

À propos des groupes de doublons
--------------------------------

Un groupe de doublons est un groupe de fichiers qui correspondent tous entre eux. Chaque groupe possède un **fichier de référence** et un ou plusieurs **fichiers en double**. Le fichier de référence est le premier fichier du groupe. Sa case de marquage est désactivée. En dessous, et en retrait, se trouvent les fichiers en double.

Vous pouvez marquer les fichiers en double, mais par défaut vous ne pouvez pas marquer le fichier de référence d'un groupe. C'est une mesure de sécurité qui empêche dupeGuru de supprimer non seulement les fichiers en double, mais aussi leur référence. Vous ne voulez sûrement pas ça, n'est-ce pas ?

Lorsque tous les fichiers d'un groupe doivent disparaître, cochez **Autoriser le marquage des références**, dans la barre au-dessus des résultats ou dans le menu **Voir** ; dupeGuru mémorise ce choix. Les fichiers de référence reçoivent alors eux aussi une case de marquage, et une référence marquée est affichée barrée. Vous marquez une référence en cliquant sur sa case de marquage, ou en la sélectionnant et en appuyant sur **Espace**. **Tout marquer** et **Inverser le marquage** laissent toujours les références de côté, et **Tout démarquer** les démarque. Un fichier provenant d'un dossier de référence ne peut jamais être marqué. Avant de supprimer, déplacer ou copier des fichiers marqués qui incluent des références, dupeGuru demande une confirmation, et les fichiers supprimés ne peuvent pas être remplacés par des liens tant que des références sont marquées. Lorsqu'une référence est supprimée ou déplacée, le fichier suivant de son groupe prend la position de référence, sans être marqué.

Ce qui détermine quels fichiers sont des références et quels fichiers sont des doublons, c'est d'abord l'état de leur dossier. Un fichier provenant d'un dossier de référence sera toujours la référence d'un groupe de doublons. Si tous les fichiers proviennent d'un dossier normal, c'est la taille qui détermine quel fichier sera la référence d'un groupe de doublons. dupeGuru suppose que vous voulez toujours garder le plus gros fichier ; ce sont donc les plus gros fichiers qui prennent la position de référence.

Vous pouvez changer manuellement le fichier de référence d'un groupe. Pour cela, sélectionnez le
fichier en double que vous voulez promouvoir en référence, puis cliquez sur
**Actions-->Transformer les fichiers sélectionnés en références**.

Examen des résultats
--------------------

Bien que vous puissiez simplement cliquer sur **Édition-->Tout marquer** puis sur **Actions-->Envoyer les fichiers marqués à la corbeille** pour supprimer rapidement tous les fichiers en double de vos résultats, il est toujours recommandé d'examiner tous les doublons avant de les supprimer.

Pour vous aider à examiner les résultats, vous pouvez afficher la **Fenêtre de détails**. Ce panneau affiche tous les détails du fichier actuellement sélectionné ainsi que ceux de sa référence. C'est très pratique pour déterminer rapidement si un doublon en est vraiment un. Vous pouvez aussi double-cliquer sur un fichier pour l'ouvrir avec l'application qui lui est associée.

Si vous avez plus de faux doublons que de vrais doublons (si votre seuil du filtre est très bas), la meilleure façon de procéder est d'examiner les doublons, de marquer les vrais doublons puis de cliquer sur **Actions-->Envoyer les fichiers marqués à la corbeille**. Si vous avez plus de vrais doublons que de faux doublons, vous pouvez plutôt marquer tous les fichiers qui sont de faux doublons et utiliser **Actions-->Retirer les fichiers marqués des résultats**.

Marquage et sélection
---------------------

Un doublon **marqué** est un doublon dont la petite case à côté est cochée. Un doublon **sélectionné** est un doublon mis en surbrillance. Les sélections multiples se font dans dupeGuru de la manière habituelle (clic avec Maj/Commande/Contrôle). Vous pouvez inverser l'état de marquage de tous les doublons sélectionnés en appuyant sur **Espace**.

Ne pas montrer les références
-----------------------------

Lorsque ce mode est activé, les doublons sont affichés sans leur fichier de référence respectif. Vous pouvez sélectionner, marquer et trier cette liste, exactement comme en mode normal.

En mode normal, les résultats de dupeGuru sont triés selon le **fichier de référence** des groupes de doublons. Cela signifie que si vous voulez, par exemple, marquer tous les doublons ayant l'extension « exe », vous ne pouvez pas simplement trier les résultats par « Type » pour regrouper tous les doublons exe, car un groupe peut être composé de fichiers de types différents. C'est là qu'intervient le mode Dupliqués seulement. Pour marquer tous vos doublons « exe », il vous suffit de :

* Activer le mode Dupliqués seulement.
* Ajouter la colonne « Type » avec le menu « Colonnes ».
* Cliquer sur cette colonne « Type » pour trier la liste par type.
* Repérer le premier doublon de type « exe ».
* Le sélectionner.
* Faire défiler la liste vers le bas pour repérer le dernier doublon de type « exe ».
* Maintenir Maj enfoncée et cliquer dessus.
* Appuyer sur Espace pour marquer tous les doublons sélectionnés.

Fichiers dans le dossier
------------------------

La colonne « Nombre de fichiers dans le dossier », que vous pouvez ajouter avec le menu « Colonnes », indique combien de fichiers des résultats, fichiers de référence compris, se trouvent dans le même dossier que chaque fichier. « Nombre de fichiers dans le dossier (sous-dossiers inclus) » compte aussi les fichiers des dossiers situés en dessous. Trier selon l'une ou l'autre regroupe les fichiers des dossiers qui contiennent le plus de doublons. Les nombres portent sur l'ensemble des résultats, quel que soit le filtre appliqué, et restent absolus en mode Delta, où ils sont en orange lorsqu'ils diffèrent de ceux de la référence.

.. _deltavalues:

Delta
-----

Si vous activez cette option, les colonnes numériques afficheront la valeur relative à la référence
du doublon au lieu des valeurs absolues. Ces valeurs delta seront aussi affichées dans une couleur
différente, l'orange, pour que vous puissiez les repérer facilement. Par exemple, si un doublon fait
1,2 Mo et que sa référence fait 1,4 Mo, la colonne Taille affichera -0,2 Mo.

De plus, les valeurs non numériques seront elles aussi en orange si leur valeur diffère de celle de
leur référence, et resteront en noir si elle est identique. Combiné au tri par colonne en mode
Dupliqués seulement, cela permet un filtrage très puissant après le scan.

Dupliqués seulement et Delta
----------------------------

Le mode Dupliqués seulement révèle toute sa puissance lorsque vous l'utilisez avec l'option Delta
activée. Lorsque vous l'activez, des valeurs relatives sont affichées au lieu de valeurs absolues.
Ainsi, si par exemple vous voulez retirer de vos résultats tous les doublons dont la taille diffère
de plus de 300 Ko de celle de leur référence, vous pouvez trier les résultats en mode Dupliqués
seulement par Taille, sélectionner tous les doublons sous -300 dans la colonne Taille, les supprimer,
puis faire de même pour les doublons au-dessus de 300 en bas de la liste.

Même chose pour les valeurs non numériques : lorsque Dupliqués seulement et Delta sont activés en
même temps, le tri par colonne regroupe les lignes selon qu'elles sont en orange ou non. Exemple :
vous avez lancé un scan par contenu, mais vous ne voulez supprimer que les doublons qui ont le même
nom de fichier ? Triez par nom de fichier, et tous les doublons dont le nom de fichier est identique
à celui de la référence seront regroupés, leur valeur étant en noir.

Vous pouvez aussi l'utiliser pour changer la priorité de référence de votre liste de doublons.
Lorsque vous faites un nouveau scan, s'il n'y a pas de dossiers de référence, le fichier de référence
de chaque groupe est le plus gros fichier. Si vous voulez changer cela, par exemple pour la date de
modification la plus récente, vous pouvez trier les résultats en mode Dupliqués seulement par date de
modification dans l'ordre **décroissant**, sélectionner tous les doublons dont la valeur delta de la
date de modification est supérieure à 0 et cliquer sur **Transformer les fichiers sélectionnés en
références**. Vous devez trier dans l'ordre décroissant parce que, si 2 fichiers d'un même groupe de
doublons sont sélectionnés lorsque vous cliquez sur **Transformer les fichiers sélectionnés en
références**, seul le premier de la liste deviendra la référence, l'autre sera ignoré. Et comme vous
voulez que le fichier modifié en dernier soit la référence, le tri décroissant vous garantit que le
premier élément de la liste sera le dernier modifié.

Filtrage
--------

dupeGuru permet le filtrage après le scan. Grâce à lui, vous pouvez restreindre vos résultats afin
d'effectuer des actions sur une partie d'entre eux. Par exemple, vous pourriez facilement marquer
tous les doublons de vos résultats dont le nom de fichier contient « copy » en utilisant le filtre.

Pour utiliser la fonction de filtrage, tapez votre filtre dans le champ de recherche « Filtre » en
haut à droite de la fenêtre des résultats. Ce que vous tapez dans ce champ sera appliqué au *chemin
complet* de chaque doublon des résultats. Seuls les *groupes* de doublons ayant au moins un doublon
correspondant au filtre seront affichés.

Pour les groupes dont tous les doublons ne correspondent pas au filtre, nous affichons quand même
tous les doublons du groupe. Cependant, les doublons qui ne correspondent pas sont en « mode
référence ». Vous pouvez donc effectuer des actions comme « Tout marquer » en étant sûr de ne marquer
que les doublons filtrés.

Pour revenir aux résultats non filtrés, videz le champ ou cliquez sur le « X ».

En mode simple (le mode par défaut), tout ce que vous tapez comme filtre est la chaîne utilisée pour
effectuer réellement le filtrage, à l'exception d'un caractère générique : **\***. Ainsi, si vous
tapez « [*] » comme filtre, il correspondra à tout ce qui contient des crochets [], quoi qu'il y ait
entre ces crochets.

Pour un filtrage plus avancé, vous pouvez activer « Utiliser les expressions régulières pour les
filtres ». La fonction de filtrage utilisera alors des **expressions régulières**. Une expression
régulière est un langage permettant de rechercher du texte. Les expliquer dépasse le cadre de ce
document. Un bon point de départ pour les apprendre est `regular-expressions.info`_.

La correspondance ne tient pas compte de la casse, aussi bien en mode simple qu'en mode expression
régulière.

Pour que le filtre corresponde, votre expression régulière n'a pas besoin de correspondre au nom de
fichier entier ; il suffit qu'il contienne une chaîne correspondant à l'expression.

Menu Fichier
------------

**Exporter en HTML :**
    Prend les résultats actuels et en crée un fichier HTML. Les
    colonnes visibles au moment où vous cliquez sur ce bouton seront les colonnes présentes dans le
    fichier XHTML. Le fichier sera automatiquement ouvert dans votre navigateur par défaut.

**Exporter en CSV :**
    Prend les résultats actuels et en crée un fichier CSV. Les
    colonnes visibles au moment où vous cliquez sur ce bouton seront les colonnes présentes dans le
    fichier XHTML. Le fichier sera automatiquement ouvert dans votre navigateur par défaut.

Menu Actions
------------

**Envoyer les fichiers marqués à la corbeille... :**
    Envoie tous les doublons marqués à la corbeille, évidemment. Avant de continuer,
    les options de suppression vous seront présentées (voir ci-dessous).
**Déplacer les fichiers marqués vers... :**
    Vous demande une destination, puis déplace tous les fichiers marqués vers cette
    destination. Le chemin du fichier source peut être recréé dans la destination, selon la
    préférence « Copie et déplacements de fichiers ».
**Copier les fichiers marqués vers... :**
    Vous demande une destination, puis copie tous les fichiers marqués vers cette
    destination. Le chemin du fichier source peut être recréé dans la destination, selon la
    préférence « Copie et déplacements de fichiers ».
**Retirer les fichiers marqués des résultats :**
    Retire tous les doublons marqués des résultats. Les fichiers eux-mêmes ne seront
    pas touchés et resteront là où ils sont.
**Retirer les fichiers sélectionnés des résultats :**
    Retire tous les doublons sélectionnés des résultats. Notez que tous les
    fichiers de référence sélectionnés seront ignorés ; seuls les doublons peuvent être retirés avec cette action.
**Ajouter les fichiers sélectionnés à la liste de fichiers ignorés :**
    Retire d'abord tous les doublons sélectionnés des résultats, puis
    ajoute la correspondance entre ce doublon et la référence actuelle à la liste des doublons ignorés.
    Cette correspondance ne réapparaîtra plus lors des scans suivants. Le doublon lui-même pourra
    revenir, mais il sera associé à un autre fichier de référence. Vous pouvez vider la liste des
    doublons ignorés en l'affichant depuis le menu « Voir », puis en utilisant le bouton « Vider ».
**Transformer les fichiers sélectionnés en références :**
    Promeut tous les doublons sélectionnés en références. Si un doublon fait
    partie d'un groupe dont le fichier de référence provient d'un dossier de référence (en bleu),
    aucune action ne sera effectuée pour ce doublon. Si plusieurs doublons d'un même groupe sont
    sélectionnés, seul le premier de chaque groupe sera promu.
**Ouvrir les fichiers sélectionnés avec l'application par défaut :**
    Ouvre le fichier avec l'application associée au type du fichier sélectionné.
**Ouvrir le dossier contenant le fichier sélectionné :**
    Ouvre le dossier contenant le fichier sélectionné.
**Invoquer une commande personnalisée :**
    Lance l'application externe que vous avez configurée dans vos préférences en passant la sélection
    actuelle comme arguments. Si la sélection comprend des fichiers de référence, pour lesquels **%d**
    et **%r** désignent le même fichier, dupeGuru demande d'abord une confirmation.
**Renommer sélectionné :**
    Vous demande un nouveau nom, puis renomme le fichier sélectionné.

Options de suppression
----------------------

Ces options influent sur la manière dont la suppression des doublons s'effectue. La plupart du temps,
vous n'avez besoin d'en activer aucune.

**Remplacer les fichiers effacés par des liens :**
    Les fichiers supprimés sont remplacés par un lien vers le fichier de référence. Vous avez le
    choix de les remplacer soit par un `lien symbolique`_, soit par un `lien physique`_. Il vaut mieux
    lire en entier les pages Wikipédia à leur sujet pour faire un choix éclairé, mais en bref, un lien
    symbolique est un raccourci vers le chemin du fichier. Si le fichier original est supprimé ou
    déplacé, le lien est rompu. Un lien physique est un lien vers le fichier *lui-même*. Ce lien vaut
    un « vrai » fichier. Ce n'est que lorsque *tous* les liens physiques vers un fichier sont
    supprimés que le fichier lui-même est supprimé.

    Sous OSX et Linux, cette fonctionnalité est entièrement prise en charge, mais sous Windows, c'est
    un peu compliqué. Windows XP ne la prend pas en charge, mais Vista et les versions ultérieures
    oui. Cependant, pour que la fonctionnalité marche, dupeGuru doit être exécuté avec les privilèges
    d'administrateur.

**Supprimer les fichiers directement :**
    Au lieu d'envoyer les fichiers à la corbeille, ils sont supprimés directement. Cette option sert
    au dépannage et vous n'avez normalement pas besoin de l'activer, sauf si dupeGuru a du mal à
    supprimer les fichiers normalement, ce qui peut arriver lorsque vous essayez de supprimer des
    fichiers sur un stockage réseau (NAS).

.. _regular-expressions.info: http://www.regular-expressions.info
.. _lien physique: http://en.wikipedia.org/wiki/Hard_link
.. _lien symbolique: http://en.wikipedia.org/wiki/Symbolic_link
