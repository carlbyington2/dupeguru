Résultats
=========

.. contents::

Quand dupeGuru a fini de chercher les doublons, il affiche ses résultats sous la forme d'une liste de groupes de doublons.

À propos des groupes de doublons
--------------------------------

Un groupe de doublons est un groupe de fichiers qui correspondent tous entre eux. Chaque groupe a un **fichier de référence** et un ou plusieurs **fichiers en double**. Le fichier de référence est le premier fichier du groupe. Sa case à cocher est désactivée. En dessous, en retrait, se trouvent les fichiers en double.

Vous pouvez marquer les fichiers en double, mais par défaut vous ne pouvez pas marquer le fichier de référence d'un groupe. C'est une mesure de sécurité pour empêcher dupeGuru de supprimer non seulement les doublons, mais aussi leur référence. Vous ne voulez sûrement pas ça, n'est-ce pas ?

Quand tous les fichiers d'un groupe doivent partir, cochez **Autoriser le marquage des références**, dans la barre au-dessus des résultats ou dans le menu **Voir** ; dupeGuru retient ce choix. Les fichiers de référence reçoivent alors eux aussi une case à cocher, et une référence marquée est affichée barrée. Vous marquez une référence en cliquant sur sa case, ou en la sélectionnant et en appuyant sur **espace**. **Tout marquer** et **Inverser le marquage** laissent toujours les références de côté, et **Tout démarquer** les démarque. Un fichier d'un dossier de référence ne peut jamais être marqué. Avant de supprimer, déplacer ou copier des fichiers marqués qui incluent des références, dupeGuru demande une confirmation, et les fichiers supprimés ne peuvent pas être remplacés par des liens tant que des références sont marquées. Quand une référence est supprimée ou déplacée, le fichier suivant de son groupe prend la position de référence, non marqué.

Ce qui détermine quels fichiers sont des références et lesquels sont des doublons, c'est d'abord l'état de leur dossier. Un fichier d'un dossier de référence sera toujours la référence dans un groupe de doublons. Si tous les fichiers viennent de dossiers normaux, c'est la taille qui détermine quel fichier sera la référence d'un groupe de doublons. dupeGuru suppose que vous voulez toujours garder le plus gros fichier, donc les plus gros fichiers prennent la position de référence.

Quand des fichiers ont la même taille, comme c'est toujours le cas dans un scan Contenu, dupeGuru préfère comme référence un fichier dont le nom ne contient pas « copy », puis un fichier dont le nom n'est pas le nom d'un autre suivi d'un numéro (comme « photo (2) »), puis celui qui est dans le dossier le plus profond, et enfin le premier par chemin.

Un groupe n'a qu'un seul fichier d'un dossier de référence, puisque deux fichiers de référence ne correspondent jamais entre eux. Quand plusieurs fichiers de dossiers de référence sont identiques entre eux et à un doublon, le groupe garde le premier d'entre eux par chemin, dans l'ordre alphabétique de leurs chemins complets, et laisse les autres hors des résultats. Ces autres fichiers de référence ne sont ni perdus ni marqués ; ils n'apparaissent simplement pas, car la référence affichée les représente déjà tous.

Vous pouvez changer manuellement le fichier de référence d'un groupe. Pour cela, sélectionnez le fichier en double que vous voulez
promouvoir en référence, et cliquez sur **Actions-->Transformer les fichiers sélectionnés en références**.

Examiner les résultats
----------------------

Bien que vous puissiez simplement cliquer sur **Marquer-->Tout marquer** puis sur **Actions-->Envoyer les fichiers marqués à la corbeille...** pour supprimer rapidement tous les doublons de vos résultats, il est toujours recommandé d'examiner tous les doublons avant de les supprimer.

Pour vous aider à examiner les résultats, vous pouvez cliquer sur **Détails** pour afficher la **Fenêtre de détails**. Ce panneau montre tous les détails du fichier actuellement sélectionné ainsi que ceux de sa référence. C'est très pratique pour déterminer rapidement si un doublon en est vraiment un. Vous pouvez aussi double-cliquer sur un fichier pour l'ouvrir avec son application associée.

Si vous avez plus de faux doublons que de vrais (si le seuil de votre filtre est très bas), la meilleure façon de procéder est d'examiner les doublons, de marquer les vrais doublons puis de cliquer sur **Actions-->Envoyer les fichiers marqués à la corbeille...**. Si vous avez plus de vrais doublons que de faux, vous pouvez plutôt marquer tous les fichiers qui sont de faux doublons, et utiliser **Actions-->Retirer les fichiers marqués des résultats**.

Marquer et sélectionner
-----------------------

Un doublon **marqué** est un doublon dont la petite case à côté contient une coche. Un doublon **sélectionné** est un doublon en surbrillance. La sélection multiple se fait dans dupeGuru de la manière habituelle (clic avec Maj/Commande/Contrôle). Vous pouvez basculer l'état de marquage de tous les doublons sélectionnés en appuyant sur **espace**.

Fichiers liés
-------------

Certains fichiers des résultats ne sont pas de simples copies : ce sont des liens en dur, des cibles de liens symboliques, ou des fichiers atteints par un dossier lié. En supprimer un n'a pas le même effet que supprimer une copie, c'est pourquoi dupeGuru signale leurs lignes par un petit symbole à droite de la colonne de marquage :

* **Deux pages superposées** : le fichier est un lien en dur, un seul fichier avec plusieurs noms. Son espace disque n'est libéré qu'à la suppression de son dernier nom ; le supprimer comme doublon de ses autres noms ne libère donc rien.
* **Une flèche pointant vers une page** : un lien symbolique des dossiers scannés pointe vers ce fichier. Supprimer ou déplacer le fichier casse ce lien. Les liens symboliques eux-mêmes n'apparaissent jamais dans les résultats.
* **Un dossier avec une flèche** : le fichier a été atteint par un dossier lié, un lien symbolique (ou, sous Windows, une jonction) vers un dossier. dupeGuru ne liste un tel fichier qu'une seule fois, voir :doc:`folders`.

Un fichier qui relève de plusieurs de ces cas affiche le premier symbole de la liste.

Survolez le symbole pour voir une info-bulle avec les autres chemins du fichier : les autres lignes de son groupe qui sont le même fichier, ses autres noms en tant que lien en dur, les liens symboliques vers lui, ou le dossier lié par lequel il a été atteint et l'endroit où mène ce dossier. Les autres noms d'un lien en dur ne peuvent être listés que sous Windows ; ailleurs, l'info-bulle en donne le nombre.

Les lignes d'un groupe qui sont le même fichier ont des symboles de la même couleur, et chacun de ces ensembles dans un groupe a sa propre couleur. Un symbole gris signifie que le fichier n'est lié qu'à des fichiers hors de son groupe.

Soyez prudent quand deux lignes d'un groupe sont le même fichier. Pour un lien en dur, supprimer un nom laisse le fichier sous ses autres noms et ne libère aucun espace. Des résultats enregistrés par une ancienne version de dupeGuru peuvent aussi lister un fichier deux fois, une fois sous son propre chemin et une fois par un dossier lié : les deux lignes sont alors un seul et même fichier, et supprimer l'une ou l'autre supprime la seule copie. Avant de supprimer, vérifiez que ce que vous gardez est un fichier à part entière, et non un autre nom ou un autre chemin du fichier que vous supprimez.

Ne pas montrer les références
-----------------------------

Quand ce mode est activé, les doublons sont affichés sans leur fichier de référence respectif. Vous pouvez sélectionner, marquer et trier cette liste, comme en mode normal.

En mode normal, les résultats de dupeGuru sont triés selon le **fichier de référence** des groupes de doublons. Cela signifie que si vous voulez, par exemple, marquer tous les doublons ayant l'extension « exe », vous ne pouvez pas simplement trier les résultats par « Type » pour avoir tous les doublons exe ensemble, car un groupe peut être composé de fichiers de plusieurs types. C'est là qu'intervient le mode Dupliqués seulement. Pour marquer tous vos doublons « exe », il vous suffit de :

* Activer le mode Dupliqués seulement.
* Ajouter la colonne « Type » avec le menu « Colonnes ».
* Cliquer sur cette colonne « Type » pour trier la liste par type.
* Repérer le premier doublon de type « exe ».
* Le sélectionner.
* Faire défiler la liste pour repérer le dernier doublon de type « exe ».
* Maintenir Maj et cliquer dessus.
* Appuyer sur Espace pour marquer tous les doublons sélectionnés.

Fichiers dans le dossier
------------------------

La colonne « Nombre de fichiers dans le dossier », que vous pouvez ajouter avec le menu « Colonnes », affiche deux nombres pour le dossier de chaque fichier : combien de ses fichiers se trouvent dans les résultats, fichiers de référence compris, et combien de fichiers il contient en tout sur le disque, par exemple « 5 / 19 ». « Nombre de fichiers dans le dossier (sous-dossiers inclus) » compte aussi les fichiers des dossiers situés en dessous, dans les deux nombres. Un dossier qui ne peut pas être lu affiche « ? » comme second nombre. Les dossiers sont lus la première fois qu'une colonne les affiche, et un dossier est relu après que dupeGuru y a supprimé, déplacé ou copié des fichiers ; compter un dossier contenant de nombreux sous-dossiers peut prendre un moment.

Trier par l'une ou l'autre colonne regroupe les fichiers des dossiers contenant le plus de doublons. Avec « Afficher les pourcentages du nombre de fichiers dans le dossier », dans le menu « Colonnes », chaque décompte affiche d'abord la part du dossier qui se trouve dans les résultats, par exemple « 26% (5/19) », et le tri se fait selon cette part. Les décomptes portent sur l'ensemble des résultats, quel que soit le filtre appliqué, et ils restent absolus en mode Delta, où ils sont en orange quand ils diffèrent de ceux de la référence.

.. _deltavalues:

Delta
-----

Si vous activez cette option, les colonnes numériques afficheront la valeur relative à la référence du doublon
au lieu des valeurs absolues. Ces valeurs delta seront aussi affichées dans une autre
couleur, orange, pour que vous les repériez facilement. Par exemple, si un doublon fait 1,2 Mo et que sa référence
fait 1,4 Mo, la colonne Taille affichera -0,2 Mo.

De plus, les valeurs non numériques seront aussi en orange si leur valeur est différente de celle de leur
référence, et resteront en noir si leur valeur est la même. Combiné au tri par colonne en mode Dupliqués
seulement, cela permet un filtrage après scan très puissant.

Dupliqués seulement et Delta
----------------------------

Le mode Dupliqués seulement révèle toute sa puissance quand vous l'utilisez avec l'option Delta activée.
Quand vous l'activez, des valeurs relatives sont affichées au lieu des valeurs absolues. Ainsi, si par exemple
vous voulez retirer de vos résultats tous les doublons qui diffèrent de plus de 300 Ko de leur
référence, vous pouvez trier les résultats en mode Dupliqués seulement par Taille, sélectionner tous les doublons sous -300 dans la
colonne Taille, les supprimer, puis faire de même pour les doublons au-dessus de 300 en bas de la liste.

Même chose pour les valeurs non numériques : quand Dupliqués seulement et Delta sont activés en même temps,
le tri par colonne regroupe les lignes selon qu'elles sont en orange ou non. Exemple : vous avez lancé un scan par
contenu, mais vous voudriez ne supprimer que les doublons qui ont le même nom de fichier ? Triez par nom de fichier
et tous les doublons dont le nom de fichier est identique à celui de la référence seront regroupés,
leur valeur étant en noir.

Vous pouvez aussi l'utiliser pour changer la priorité de référence de votre liste de doublons. Quand vous faites un nouveau
scan, s'il n'y a pas de dossiers de référence, le fichier de référence de chaque groupe est le plus gros fichier. Si
vous voulez changer cela, par exemple pour la date de modification la plus récente, vous pouvez trier les résultats en mode Dupliqués
seulement par date de modification dans l'ordre **décroissant**, sélectionner tous les doublons dont la valeur delta de date de modification
est supérieure à 0 et cliquer sur **Transformer les fichiers sélectionnés en références**. L'ordre de tri doit être
décroissant parce que si 2 fichiers d'un même groupe de doublons sont sélectionnés
quand vous cliquez sur **Transformer les fichiers sélectionnés en références**, seul le premier de la liste deviendra
la référence, l'autre sera ignoré. Et puisque vous voulez que le fichier modifié en dernier soit la référence,
l'ordre de tri décroissant vous assure que le premier élément de la liste sera le dernier
modifié.

Filtrage
--------

dupeGuru permet le filtrage après le scan. Avec lui, vous pouvez restreindre vos résultats pour effectuer
des actions sur une partie d'entre eux. Par exemple, vous pourriez facilement marquer tous les doublons dont le nom de fichier
contient « copy » à l'aide du filtre.

Pour utiliser la fonction de filtrage, tapez votre filtre dans le champ de recherche « Filtre » en haut à droite
de la fenêtre des résultats. Ce que vous tapez dans ce champ sera appliqué au *chemin complet* de chaque
doublon des résultats. Seuls les *groupes* de doublons ayant au moins un doublon correspondant au filtre
seront affichés.

Quand certains groupes contiennent des doublons qui ne correspondent pas tous au filtre, nous montrons quand même tous les doublons
du groupe. Cependant, les doublons qui ne correspondent pas sont en « mode référence ». Vous pouvez donc effectuer
des actions comme « Tout marquer » en étant sûr de ne marquer que les doublons filtrés.

Pour revenir aux résultats non filtrés, videz le champ ou cliquez sur le « X ».

En mode simple (le mode par défaut), ce que vous tapez comme filtre est la chaîne utilisée pour effectuer
le filtrage proprement dit, à l'exception d'un caractère générique : **\***. Ainsi, si vous tapez « [*] » comme
filtre, il correspondra à tout ce qui contient des crochets [], quel que soit leur contenu.

Pour un filtrage plus avancé, vous pouvez activer « Utiliser les expressions régulières pour les filtres ». La fonction
de filtrage utilisera alors des **expressions régulières**. Une expression régulière est un langage permettant de trouver du texte.
Les expliquer dépasse le cadre de ce document. Un bon point de départ pour les apprendre est
`regular-expressions.info`_.

Les correspondances sont insensibles à la casse en mode simple comme en mode expressions régulières.

Pour que le filtre corresponde, votre expression régulière n'a pas besoin de correspondre au nom de fichier entier, il
suffit qu'elle contienne une chaîne correspondant à l'expression.

Menu Fichier
------------
**Sauvegarder les résultats...**
    Sauvegarde les résultats actuels dans un fichier local.

**Exporter en HTML :**
    Prend les résultats actuels et crée un fichier HTML à partir d'eux. Les
    colonnes visibles quand vous cliquez sur ce bouton seront les colonnes présentes dans le fichier
    XHTML. Le fichier sera automatiquement ouvert dans votre navigateur par défaut.

**Exporter en CSV :**
    Prend les résultats actuels et crée un fichier CSV à partir d'eux. Les
    colonnes visibles quand vous cliquez sur ce bouton seront les colonnes présentes dans le fichier
    XHTML. Le fichier sera automatiquement ouvert dans votre navigateur par défaut.

Menu Actions
------------

**Envoyer les fichiers marqués à la corbeille... :**
    Envoie tous les doublons marqués à la corbeille, évidemment. Avant de continuer,
    les options de suppression vous seront présentées (voir plus bas).
**Déplacer les fichiers marqués vers... :**
    Vous demande une destination, puis déplace tous les fichiers marqués vers cette
    destination. Le chemin d'origine des fichiers peut être recréé dans la destination, selon la
    préférence « Copie et déplacements de fichiers ».
**Copier les fichiers marqués vers... :**
    Vous demande une destination, puis copie tous les fichiers marqués vers cette
    destination. Le chemin d'origine des fichiers peut être recréé dans la destination, selon la
    préférence « Copie et déplacements de fichiers ».
**Retirer les fichiers marqués des résultats :**
    Retire tous les doublons marqués des résultats. Les fichiers eux-mêmes
    ne seront pas touchés et resteront où ils sont.
**Retirer les fichiers sélectionnés des résultats :**
    Retire tous les doublons sélectionnés des résultats. Notez que tous les
    fichiers de référence sélectionnés seront ignorés ; seuls les doublons peuvent être retirés avec cette action.
**Ajouter les fichiers sélectionnés à la liste de fichiers ignorés :**
    Retire d'abord tous les doublons sélectionnés des résultats, puis
    ajoute la correspondance entre ce doublon et la référence actuelle à la liste des doublons ignorés. Cette correspondance
    ne réapparaîtra plus lors des scans suivants. Le doublon lui-même pourra revenir, mais il sera
    associé à un autre fichier de référence. Vous pouvez vider la liste des doublons ignorés en l'affichant depuis le
    menu « Voir », puis en utilisant le bouton « Vider ».
**Transformer les fichiers sélectionnés en références :**
    Promeut tous les doublons sélectionnés en référence. Si un doublon fait
    partie d'un groupe dont le fichier de référence provient d'un dossier de référence (en bleu), aucune
    action ne sera effectuée pour ce doublon. Si plusieurs doublons d'un même groupe sont
    sélectionnés, seul le premier de chaque groupe sera promu.
**Ouvrir les fichiers sélectionnés avec l'application par défaut :**
    Ouvre le fichier avec l'application associée au type du fichier sélectionné.
**Ouvrir le dossier contenant le fichier sélectionné :**
    Ouvre le dossier contenant le fichier sélectionné.
**Invoquer une commande personnalisée :**
    Invoque l'application externe que vous avez configurée dans vos préférences en passant la sélection actuelle
    comme arguments. Si la sélection inclut des fichiers de référence, pour lesquels **%d** et
    **%r** désignent le même fichier, dupeGuru demande d'abord une confirmation.
**Renommer sélectionné :**
    Vous demande un nouveau nom, puis renomme le fichier sélectionné.

Options de suppression
----------------------

Ces options modifient la façon dont la suppression des doublons s'effectue. La plupart du temps, vous n'avez besoin d'activer
aucune d'entre elles.

**Remplacer les fichiers effacés par des liens :**
    Les fichiers supprimés sont remplacés par un lien vers le fichier de référence. Vous avez le choix de les remplacer
    soit par un `lien symbolique`_, soit par un `lien en dur`_. Il vaut mieux lire en entier les
    pages Wikipédia à leur sujet pour faire un choix éclairé, mais en bref, un lien symbolique est un raccourci vers
    le chemin du fichier. Si le fichier d'origine est supprimé ou déplacé, le lien est brisé. Un lien en dur est un
    lien vers le fichier *lui-même*. Ce lien vaut un « vrai » fichier. Ce n'est que quand *tous* les liens en dur vers un
    fichier sont supprimés que le fichier lui-même est supprimé.

    Sous OSX et Linux, cette fonctionnalité est entièrement prise en charge, mais sous Windows, c'est un peu compliqué.
    Windows XP ne la prend pas en charge, mais Vista et les versions ultérieures oui. Cependant, pour que la fonctionnalité marche,
    dupeGuru doit s'exécuter avec des privilèges d'administrateur.

**Supprimer les fichiers directement :**
    Au lieu d'envoyer les fichiers à la corbeille, les supprime directement. Ceci sert au
    dépannage et vous n'avez normalement pas besoin de l'activer, sauf si dupeGuru a des problèmes pour
    supprimer les fichiers normalement, ce qui peut arriver quand vous essayez de supprimer des fichiers sur un stockage
    réseau (NAS).

.. _regular-expressions.info: http://www.regular-expressions.info
.. _lien en dur: http://en.wikipedia.org/wiki/Hard_link
.. _lien symbolique: http://en.wikipedia.org/wiki/Symbolic_link
