Foire aux questions
===================

.. contents::

Qu'est-ce que dupeGuru ?
------------------------

dupeGuru est un outil pour trouver des fichiers en double sur votre ordinateur. Il possède trois
modes de fonctionnement : Standard, Musique et Image. Chaque mode a ses propres préférences
spécialisées.

Chaque mode propose plusieurs types de scan, comme le nom de fichier, le contenu ou les tags.
Certains types de scan disposent d'un algorithme avancé de correspondance approximative qui vous
permet de trouver des doublons que d'autres outils de recherche de doublons, plus rigides, ne
trouvent pas.

Qu'est-ce qui le rend spécial ?
-------------------------------

C'est surtout sa capacité de personnalisation. Il existe de nombreuses options de scan qui vous
permettent d'obtenir le type de résultats que vous recherchez vraiment.

L'utilisation de dupeGuru est-elle sûre ?
-----------------------------------------

Très sûre. dupeGuru a été conçu pour que vous ne supprimiez pas des fichiers que vous ne vouliez pas
supprimer. Il y a d'abord le système de dossiers de référence, qui vous permet de définir des
dossiers dans lesquels vous ne voulez **absolument pas** que dupeGuru vous laisse supprimer des
fichiers, puis le système de référence de groupe, qui garantit que vous conserverez **toujours** au
moins un membre de chaque groupe de doublons.

Comment puis-je signaler un bogue ou suggérer une fonctionnalité ?
------------------------------------------------------------------

dupeGuru est hébergé sur `GitHub`_, et c'est aussi là que les tickets sont suivis. La meilleure façon
de signaler un bogue ou de suggérer une fonctionnalité est de créer un compte sur GitHub et
d'`ouvrir un ticket`_.

La case de marquage d'un fichier que je veux supprimer est désactivée. Que dois-je faire ?
------------------------------------------------------------------------------------------

Vous ne pouvez pas marquer la référence (le premier fichier) d'un groupe de doublons. Vous pouvez en
revanche promouvoir un fichier en double au rang de référence. Ainsi, si un fichier que vous voulez
marquer est la référence, sélectionnez dans le groupe un fichier en double que vous voulez promouvoir
en référence, et cliquez sur **Actions-->Transformer les fichiers sélectionnés en références**. Si le
fichier de référence provient d'un dossier de référence (nom de fichier écrit en bleu), vous ne
pouvez pas le retirer de la position de référence.

J'ai un dossier dont je ne veux vraiment pas supprimer de fichiers.
-------------------------------------------------------------------

Si vous voulez être sûr que dupeGuru ne supprimera jamais de fichiers d'un dossier particulier,
veillez à mettre son état sur **Référence** dans la :doc:`folders`.

Que signifie la mention « (X hors-groupe) » dans la barre d'état ?
------------------------------------------------------------------

Dans certains cas, certaines correspondances ne sont pas incluses dans les résultats finaux pour des
raisons de sécurité. Prenons un exemple. Nous avons 3 fichiers : A, B et C. Nous les scannons avec un
seuil du filtre bas. Le scanner détermine que A correspond à B, que A correspond à C, mais que B ne
correspond **pas** à C. Ici, dupeGuru a en quelque sorte un problème. Il ne peut pas créer un groupe
de doublons contenant A, B et C, car tous les fichiers du groupe ne correspondraient pas entre eux. Il
pourrait créer 2 groupes : un groupe A-B et un groupe A-C, mais il ne le fera pas, pour des raisons
de sécurité. Réfléchissons-y : si B ne correspond pas à C, cela signifie probablement que B, C ou les
deux ne sont pas réellement des doublons. S'il y avait 2 groupes (A-B et A-C), vous finiriez par
supprimer à la fois B et C. Et si l'un d'eux n'est pas un doublon, ce n'est vraiment pas ce que vous
voulez, n'est-ce pas ? Ce que fait donc dupeGuru dans un tel cas, c'est d'écarter la correspondance
A-C (et d'ajouter une mention dans la barre d'état). Ainsi, si vous supprimez B et relancez un scan,
vous aurez une correspondance A-C dans vos prochains résultats.

Je veux marquer tous les fichiers d'un dossier précis. Que puis-je faire ?
--------------------------------------------------------------------------

Activez le mode :doc:`Dupliqués seulement <results>` et cliquez sur la colonne Dossier pour trier vos
doublons par dossier. Il vous sera alors facile de sélectionner tous les doublons d'un même dossier,
puis d'appuyer sur Espace pour marquer tous les doublons sélectionnés.

Je veux retirer tous les fichiers dont la taille diffère de plus de 300 Ko de celle de leur fichier de référence. Que puis-je faire ?
-------------------------------------------------------------------------------------------------------------------------------------

* Activez le mode :doc:`Dupliqués seulement <results>`.
* Activez le mode **Delta**.
* Cliquez sur la colonne « Taille » pour trier les résultats par taille.
* Sélectionnez tous les doublons en dessous de -300.
* Cliquez sur **Retirer les fichiers sélectionnés des résultats**.
* Sélectionnez tous les doublons au-dessus de 300.
* Cliquez sur **Retirer les fichiers sélectionnés des résultats**.

Je veux que mes fichiers modifiés le plus récemment deviennent les fichiers de référence. Que puis-je faire ?
-------------------------------------------------------------------------------------------------------------

* Activez le mode :doc:`Dupliqués seulement <results>`.
* Activez le mode **Delta**.
* Cliquez sur la colonne « Modification » pour trier les résultats par date de modification.
* Cliquez de nouveau sur la colonne « Modification » pour inverser l'ordre de tri.
* Sélectionnez tous les doublons au-dessus de 0.
* Cliquez sur **Transformer les fichiers sélectionnés en références**.

Je veux marquer tous les doublons contenant le mot « copy ». Comment faire ?
----------------------------------------------------------------------------

* Tapez « copy » dans le champ « Filtre » en haut à droite de la fenêtre des résultats.
* Cliquez sur **Marquer --> Tout marquer**.

Je veux retirer toutes les chansons dont la durée diffère de plus de 3 secondes de celle de leur fichier de référence. Que puis-je faire ?
------------------------------------------------------------------------------------------------------------------------------------------

* Activez le mode :doc:`Dupliqués seulement <results>`.
* Activez le mode **Delta**.
* Cliquez sur la colonne « Temps » pour trier les résultats par durée.
* Sélectionnez tous les doublons en dessous de -00:03.
* Cliquez sur **Retirer les fichiers sélectionnés des résultats**.
* Sélectionnez tous les doublons au-dessus de 00:03.
* Cliquez sur **Retirer les fichiers sélectionnés des résultats**.

Je veux que mes chansons au débit binaire le plus élevé deviennent les fichiers de référence. Que puis-je faire ?
-----------------------------------------------------------------------------------------------------------------

* Activez le mode :doc:`Dupliqués seulement <results>`.
* Activez le mode **Delta**.
* Cliquez sur la colonne « Bitrate » pour trier les résultats par débit binaire.
* Cliquez de nouveau sur la colonne « Bitrate » pour inverser l'ordre de tri.
* Sélectionnez tous les doublons au-dessus de 0.
* Cliquez sur **Transformer les fichiers sélectionnés en références**.

Je ne veux pas que les versions [live] et [remix] de mes chansons soient comptées comme des doublons. Comment faire ?
---------------------------------------------------------------------------------------------------------------------

Si votre seuil de comparaison est suffisamment bas, vous retrouverez probablement des versions live et
remix de vos chansons dans vos résultats. Vous ne pouvez rien faire pour l'empêcher, mais vous pouvez
facilement les retirer de vos résultats après le scan : grâce au filtrage après scan. Si, par exemple,
vous voulez retirer toutes les chansons contenant quoi que ce soit entre crochets [] :

* Tapez « [*] » dans le champ « Filtre » en haut à droite de la fenêtre des résultats.
* Cliquez sur **Marquer --> Tout marquer**.
* Cliquez sur **Actions --> Retirer les fichiers sélectionnés des résultats**.

Le curseur « Seuil du filtre » des préférences ne bouge pas !
-------------------------------------------------------------

Ce curseur n'est pertinent que pour les types de scan qui gèrent l'« approximation ». De nombreux types
de scan, comme le type « Contenu », ne gèrent que les correspondances exactes. Lorsque ces types sont
sélectionnés, le curseur est désactivé.

Sur certains systèmes d'exploitation, il est plus difficile que sur d'autres de voir qu'il est
désactivé, mais si vous ne pouvez pas déplacer le curseur, cela signifie que cette préférence n'a pas
d'effet avec votre type de scan actuel.

J'ai essayé d'envoyer mes doublons à la corbeille, mais dupeGuru me dit qu'il ne peut pas le faire. Pourquoi ? Que puis-je faire ?
----------------------------------------------------------------------------------------------------------------------------------

La plupart du temps, si dupeGuru ne peut pas envoyer de fichiers à la corbeille, c'est à cause des
permissions des fichiers. Vous avez besoin des permissions d'*écriture* sur les fichiers que vous
voulez envoyer à la corbeille.

Si dupeGuru vous pose toujours problème après avoir corrigé vos permissions, essayez d'activer
l'option « Supprimer les fichiers directement » qui vous est proposée lorsque vous lancez l'envoi à la
corbeille. Les fichiers ne seront alors pas envoyés à la corbeille, mais supprimés immédiatement.
Dans certains cas, par exemple sur un stockage réseau (NAS), cela a fonctionné alors que la
suppression normale échouait.

Pourquoi le scan par contenu du mode Image est-il si lent ?
-----------------------------------------------------------

Cette méthode de scan est très différente des autres méthodes. Elle peut détecter des photos en double
même si elles ne sont pas exactement identiques. Cette capacité très pratique a un coût : le temps.
Chaque image doit être comparée individuellement et de manière approximative à toutes les autres, ce
qui demande beaucoup de puissance de calcul.

Si vous avez seulement besoin de trouver des doublons exacts, utilisez simplement le mode standard de
dupeGuru avec la méthode de scan Contenu. Si vos photos ont des tags EXIF, vous pouvez aussi essayer
la méthode de scan « EXIF », qui est beaucoup plus rapide.

Où se trouvent les fichiers utilisateur ?
-----------------------------------------

Pour une raison ou une autre, vous souhaitez supprimer ou modifier les fichiers utilisateur de
dupeGuru (journaux de débogage, caches, etc.). Leur emplacement dépend de votre plateforme :

* Linux : ``~/.local/share/data/Hardcoded Software/dupeGuru``
* Mac OS X : ``~/Library/Application Support/dupeGuru``

Les préférences sont stockées ailleurs :

* Linux : ``~/.config/Hardcoded Software/dupeGuru.conf``
* Mac OS X : dans le système intégré ``defaults``, sous ``com.hardcoded-software.dupeguru``

.. _GitHub: https://github.com/carlbyington2/dupeguru
.. _ouvrir un ticket: https://github.com/carlbyington2/dupeguru/issues
