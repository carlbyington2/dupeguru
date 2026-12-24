Foire aux questions
===================

.. contents::

Qu'est-ce que dupeGuru ?
------------------------

dupeGuru est un outil pour trouver des fichiers en double sur votre ordinateur. Il a trois modes de fonctionnement :
Standard, Musique et Image. Chaque mode a ses propres préférences spécialisées.

Chaque mode a plusieurs types de scan, comme le nom de fichier, le contenu ou les tags. Certains types de scan offrent
un algorithme avancé de correspondance approximative, qui vous permet de trouver des doublons que d'autres outils
de recherche de doublons, plus rigides, ne trouvent pas.

Qu'est-ce qui le rend spécial ?
-------------------------------

C'est surtout une question de personnalisation. Il y a beaucoup d'options de scan qui vous permettent d'obtenir le
type de résultats que vous cherchez vraiment.

Utiliser dupeGuru est-il sûr ?
------------------------------

Très sûr. dupeGuru a été conçu pour que vous ne supprimiez pas de fichiers que vous ne vouliez pas supprimer.
D'abord, il y a le système des dossiers de référence, qui vous permet de définir des dossiers dans lesquels vous ne voulez
**absolument pas** que dupeGuru vous laisse supprimer des fichiers, et ensuite il y a le système de référence de groupe,
qui garantit que vous garderez **toujours** au moins un membre du groupe de doublons.

Comment signaler un bogue ou suggérer une fonctionnalité ?
----------------------------------------------------------

dupeGuru est hébergé sur `GitHub`_ et c'est aussi là que les tickets sont suivis. La meilleure façon de signaler un
bogue ou de suggérer une fonctionnalité est de vous inscrire sur GitHub et d'`ouvrir un ticket`_.

La case à cocher d'un fichier que je veux supprimer est désactivée. Que dois-je faire ?
---------------------------------------------------------------------------------------

Vous ne pouvez pas marquer la référence (le premier fichier) d'un groupe de doublons. Ce que vous pouvez faire, en revanche, c'est
promouvoir un fichier en double en référence. Ainsi, si un fichier que vous voulez marquer est la référence, sélectionnez un
fichier en double du groupe que vous voulez promouvoir en référence, et cliquez sur
**Actions-->Transformer les fichiers sélectionnés en références**. Si le fichier de référence provient d'un dossier de référence
(nom de fichier écrit en bleu), vous ne pouvez pas le retirer de la position de référence.

J'ai un dossier dans lequel je ne veux vraiment pas supprimer de fichiers.
--------------------------------------------------------------------------

Si vous voulez être sûr que dupeGuru ne supprimera jamais de fichier d'un dossier particulier, veillez à
mettre son état sur **Référence** dans :doc:`folders`.

Que signifie cette mention « (X hors-groupe) » dans la barre d'état ?
---------------------------------------------------------------------

Dans certains cas, certaines correspondances ne sont pas incluses dans les résultats finaux, pour des raisons de sécurité. Prenons
un exemple. Nous avons 3 fichiers : A, B et C. Nous les scannons avec un seuil de filtre bas. Le scanner
détermine que A correspond à B, que A correspond à C, mais que B ne correspond **pas** à C. Là, dupeGuru
a un petit problème. Il ne peut pas créer un groupe de doublons contenant A, B et C, car tous les
fichiers du groupe ne correspondraient pas entre eux. Il pourrait créer 2 groupes : un groupe A-B puis un groupe A-C,
mais il ne le fera pas, pour des raisons de sécurité. Réfléchissons : si B ne correspond pas à C, cela
signifie probablement que B, C ou les deux ne sont pas vraiment des doublons. S'il y avait 2 groupes (A-B
et A-C), vous finiriez par supprimer à la fois B et C. Et si l'un d'eux n'est pas un doublon, ce n'est
vraiment pas ce que vous voulez, n'est-ce pas ? Ce que fait dupeGuru dans un tel cas, c'est écarter la
correspondance A-C (et ajouter une mention dans la barre d'état). Ainsi, si vous supprimez B et relancez un scan, vous
aurez une correspondance A-C dans vos résultats suivants.

Dans les scans par mots, elle compte aussi les fichiers de référence laissés de côté parce qu'ils
sont identiques à la référence du groupe.

Je veux marquer tous les fichiers d'un dossier précis. Que puis-je faire ?
--------------------------------------------------------------------------

Activez le mode :doc:`Dupliqués seulement <results>` et cliquez sur la colonne Dossier pour trier vos doublons
par dossier. Il vous sera alors facile de sélectionner tous les doublons d'un même dossier, puis
d'appuyer sur Espace pour marquer tous les doublons sélectionnés.

Je veux retirer tous les fichiers qui diffèrent de plus de 300 Ko de leur fichier de référence. Que puis-je faire ?
-------------------------------------------------------------------------------------------------------------------

* Activez le mode :doc:`Dupliqués seulement <results>`.
* Activez le mode **Delta**.
* Cliquez sur la colonne « Taille » pour trier les résultats par taille.
* Sélectionnez tous les doublons en dessous de -300.
* Cliquez sur **Retirer les fichiers sélectionnés des résultats**.
* Sélectionnez tous les doublons au-dessus de 300.
* Cliquez sur **Retirer les fichiers sélectionnés des résultats**.

Je veux que mes fichiers modifiés le plus récemment soient les fichiers de référence. Que puis-je faire ?
---------------------------------------------------------------------------------------------------------

* Activez le mode :doc:`Dupliqués seulement <results>`.
* Activez le mode **Delta**.
* Cliquez sur la colonne « Modification » pour trier les résultats par date de modification.
* Cliquez de nouveau sur la colonne « Modification » pour inverser l'ordre de tri.
* Sélectionnez tous les doublons au-dessus de 0.
* Cliquez sur **Transformer les fichiers sélectionnés en références**.

Je veux marquer tous les doublons contenant le mot « copy ». Comment faire ?
----------------------------------------------------------------------------

* Tapez « copy » dans le champ de recherche « Filtre » en haut à droite de la fenêtre des résultats.
* Cliquez sur **Marquer-->Tout marquer**.

Je veux retirer toutes les chansons qui diffèrent de plus de 3 secondes de leur fichier de référence. Que puis-je faire ?
-------------------------------------------------------------------------------------------------------------------------

* Activez le mode :doc:`Dupliqués seulement <results>`.
* Activez le mode **Delta**.
* Cliquez sur la colonne « Temps » pour trier les résultats par durée.
* Sélectionnez tous les doublons en dessous de -00:03.
* Cliquez sur **Retirer les fichiers sélectionnés des résultats**.
* Sélectionnez tous les doublons au-dessus de 00:03.
* Cliquez sur **Retirer les fichiers sélectionnés des résultats**.

Je veux que mes chansons au bitrate le plus élevé soient les fichiers de référence. Que puis-je faire ?
-------------------------------------------------------------------------------------------------------

* Activez le mode :doc:`Dupliqués seulement <results>`.
* Activez le mode **Delta**.
* Cliquez sur la colonne « Bitrate » pour trier les résultats par bitrate.
* Cliquez de nouveau sur la colonne « Bitrate » pour inverser l'ordre de tri.
* Sélectionnez tous les doublons au-dessus de 0.
* Cliquez sur **Transformer les fichiers sélectionnés en références**.

Je ne veux pas que les versions [live] et [remix] de mes chansons soient comptées comme des doublons. Comment faire ?
---------------------------------------------------------------------------------------------------------------------

Si votre seuil de comparaison est assez bas, vous vous retrouverez probablement avec les versions live et remix
de vos chansons dans vos résultats. Vous ne pouvez rien faire pour l'empêcher, mais vous pouvez
facilement les retirer de vos résultats après le scan : grâce au filtrage après
scan. Si, par exemple, vous voulez retirer toutes les chansons ayant quelque chose entre crochets
[] :

* Tapez « [*] » dans le champ « Filtre » en haut à droite de la fenêtre des résultats.
* Cliquez sur **Marquer-->Tout marquer**.
* Cliquez sur **Actions-->Retirer les fichiers sélectionnés des résultats**.

Le curseur « Seuil du filtre » des préférences ne bouge pas !
-------------------------------------------------------------

Ce curseur ne concerne que les types de scan qui gèrent l'« approximation ». De nombreux types de scan, comme le
type « Contenu », ne gèrent que les correspondances exactes. Quand ces types sont sélectionnés, le curseur est désactivé.

Sur certains systèmes, il est plus difficile que sur d'autres de voir qu'il est désactivé, mais si vous ne pouvez pas déplacer le
curseur, cela signifie que cette préférence n'a pas d'effet pour votre type de scan actuel.

J'ai essayé d'envoyer mes doublons à la corbeille, mais dupeGuru me dit qu'il ne peut pas. Pourquoi ? Que puis-je faire ?
-------------------------------------------------------------------------------------------------------------------------

La plupart du temps, si dupeGuru ne peut pas envoyer des fichiers à la corbeille, c'est à cause des permissions des fichiers.
Vous avez besoin de permissions en *écriture* sur les fichiers que vous voulez envoyer à la corbeille.

Si dupeGuru pose toujours problème après avoir corrigé vos permissions, essayez d'activer l'option « Supprimer les fichiers
directement » qui vous est proposée quand vous lancez **Envoyer les fichiers marqués à la corbeille...**. Les fichiers ne seront alors pas envoyés
à la corbeille, mais supprimés immédiatement. Dans certains cas, par exemple sur un stockage réseau
(NAS), cela a fonctionné alors que la suppression normale échouait.

Pourquoi le scan par contenu du mode Image est-il si lent ?
-----------------------------------------------------------

Cette méthode de scan est très différente des autres méthodes. Elle peut détecter des photos en double même si elles
ne sont pas exactement identiques. Cette capacité bien pratique a un coût : le temps. Chaque image doit être
comparée individuellement et de façon approximative à toutes les autres (du moins à toutes celles du même
ensemble de correspondances possibles), ce qui demande beaucoup de puissance de calcul.

Si vous n'avez besoin de trouver que des doublons exacts, utilisez simplement le mode standard de dupeGuru avec la
méthode de scan Contenu. Si vos photos ont des tags EXIF, vous pouvez aussi essayer la méthode de scan « EXIF », qui
est beaucoup plus rapide.

Où se trouvent les fichiers utilisateur ?
-----------------------------------------

Pour une raison ou une autre, vous aimeriez supprimer ou modifier les fichiers utilisateur de dupeGuru (journaux de débogage, caches, etc.).
Leur emplacement dépend de votre plateforme :

* Linux : ``~/.local/share/Hardcoded Software/dupeGuru``
* Mac OS X : ``~/Library/Application Support/Hardcoded Software/dupeGuru``
* Windows : ``%APPDATA%\Hardcoded Software\dupeGuru``
* Windows, copie portable (le téléchargement ``.zip``) : le dossier ``data`` à côté du programme

Les préférences sont stockées ailleurs :

* Linux : ``~/.config/Hardcoded Software/dupeGuru.conf``
* Mac OS X : dans le système intégré ``defaults``, sous ``com.hardcoded-software.dupeGuru``
* Windows : ``%APPDATA%\Hardcoded Software\dupeGuru\settings.ini``
* Windows, copie portable : le fichier ``settings.ini`` à côté du programme

.. _GitHub: https://github.com/carlbyington2/dupeguru
.. _ouvrir un ticket: https://github.com/carlbyington2/dupeguru/issues
