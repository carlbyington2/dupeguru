Contribuer à dupeGuru
=====================

dupeGuru a commencé comme un shareware (donc propriétaire) et n'a donc pas d'héritage en matière de
construction de communauté. Il est `devenu open source`_ depuis un moment maintenant et, bien que j'aie (« je » étant Virgil
Dupras, l'auteur du logiciel) toujours voulu que d'autres personnes que moi travaillent sur dupeGuru, je
n'ai pas réussi à les attirer.

Depuis la fin de 2013, je consacre beaucoup d'efforts à la
:doc:`documentation développeur </developer/index>` de dupeGuru et je prends plus au sérieux mon engagement à créer
une communauté autour de ce projet.

Alors, quelles que soient vos compétences, si contribuer à dupeGuru vous intéresse, n'hésitez pas. Normalement,
cette documentation devrait suffire pour vous lancer, mais si ce n'est pas le cas, alors **s'il vous plaît**,
ouvrez une discussion sur https://github.com/carlbyington2/dupeguru/discussions.  Si, dans une situation quelconque, vous
souhaitez contribuer mais qu'un doute vous empêche d'aller plus loin, contactez-moi.
Je préfère de loin passer du temps à déterminer avec vous si (et comment) vous pouvez contribuer plutôt que de
risquer de manquer cette occasion.

Processus de développement
--------------------------

* `Dépôt du code source`_
* `Gestionnaire de tickets`_

Le code source de dupeGuru se trouve sur GitHub et est donc géré dans un dépôt Git. Vous devriez à tout moment
pouvoir compiler depuis les sources une copie toute fraîche de la branche ``master`` en suivant les instructions du
fichier ``README.md`` à la racine de ce projet. Si vous n'y arrivez pas, c'est un bogue. Merci de le signaler.

``master`` est la branche principale de développement, et représente donc ce qui sera inclus dans la
prochaine version majeure. Si nécessaire, nous créons des branches de maintenance pour les corrections de bogues de la
version majeure actuelle.

Lors de l'implémentation d'une grosse fonctionnalité, il est possible qu'elle ait sa propre branche jusqu'à
ce qu'elle soit assez stable pour être fusionnée dans ``master``.

Chaque version est étiquetée (tag), le nom du tag contenant l'édition (pour les anciennes versions) et son numéro de version.
Par exemple, la version 6.6.0 de dupeGuru ME porte le tag ``me6.6.0``. Les versions plus récentes portent seulement
le numéro de version (car les éditions n'existent plus), par exemple ``4.0.0``.

Une fois que vous savez compiler le logiciel, la :doc:`documentation développeur </developer/index>` devrait
suffire pour commencer le développement proprement dit. Cela dit, une bonne documentation est une tâche très
difficile et, dans le cas de dupeGuru, cette documentation était pratiquement inexistante jusqu'à
tard dans le projet ; elle est donc encore incomplète.

Cependant, je suis déterminé à remédier à cette situation, donc s'il vous manque la documentation nécessaire
pour comprendre quelque chose dans ce code, contactez-moi.

Tâches pour les non-développeurs
--------------------------------

**Créer et commenter des tickets**. La façon de loin la plus utile pour un utilisateur qui n'est pas développeur de
contribuer à un projet logiciel est de documenter minutieusement un bogue ou une demande de fonctionnalité. La plupart
du temps, ce que nous recevons en tant que développeurs, ce sont des e-mails du genre « l'appli plante », et nous passons beaucoup de temps
à essayer de trouver la cause de ce bogue. En décrivant correctement la nature et le contexte d'un plantage
(on apprend à le faire avec l'expérience, en tant qu'utilisateur qui signale des bogues), vous aidez énormément les développeurs,
vous n'avez pas idée.

C'est la même chose pour les demandes de fonctionnalités. Une description de demande de fonctionnalité, quand on a
déjà réfléchi à la façon dont une telle fonctionnalité s'intégrerait dans la conception actuelle, est précieuse pour les développeurs
et les aide à établir une feuille de route claire pour le projet.

Donc, même si vous n'êtes pas développeur, vous pouvez toujours ouvrir un compte GitHub et créer ou commenter des tickets.
Votre contribution sera très appréciée.

**Documentation**. C'est un peu plus délicat, car la documentation de dupeGuru est écrite dans un langage de balisage
assez complexe, `Sphinx`_ (basé sur `reST`_). Pour travailler correctement sur la documentation,
il faut connaître ce langage. Je ne pense pas qu'apprendre ce langage soit hors de portée
d'un non-développeur, mais cela peut être une tâche intimidante.

Cela dit, s'il s'agit d'une modification mineure de la documentation, rien ne vous empêche d'ouvrir
un ticket (il existe une étiquette pour les tickets de documentation, donc ce genre de ticket a sa place dans le
gestionnaire) décrivant la modification que vous proposez, et je me ferai un plaisir de l'effectuer moi-même (si
elle est pertinente, bien sûr).

Même si c'est une contribution plus importante à la documentation que vous voulez faire, cela ne me dérangerait probablement pas
de faire la mise en forme moi-même. Mais dans ce cas, il vaut mieux me contacter d'abord pour nous assurer que nous
sommes d'accord sur ce qui doit être ajouté à la documentation.

**Traduction**. Créer une traduction ou améliorer une traduction existante est une très bonne façon de contribuer à
dupeGuru.

.. _devenu open source: https://www.hardcoded.net/articles/free-as-in-speech-fair-as-in-trade
.. _Dépôt du code source: https://github.com/carlbyington2/dupeguru
.. _Gestionnaire de tickets: https://github.com/carlbyington2/issues
.. _Sphinx: http://sphinx-doc.org/
.. _reST: http://en.wikipedia.org/wiki/ReStructuredText
