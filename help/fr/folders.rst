Sélection des dossiers
======================

La première fenêtre que vous voyez au lancement de dupeGuru est la fenêtre de sélection des dossiers. Cette fenêtre
contient les informations de base dont dupeGuru a besoin pour lancer un scan :

* Un choix de mode de l'application
* Un choix de type de scan
* Les dossiers à scanner

Mode de l'application
---------------------

dupeGuru a trois modes principaux : Standard, Musique et Image.

Standard convient à tous les types de fichiers. C'est donc le mode le plus polyvalent, mais il lui manque
les fonctionnalités spécialisées des autres modes.

Le mode Musique ne scanne que les fichiers musicaux, mais il permet de comparer les tags et sa fenêtre de résultats a de nombreuses
colonnes d'informations liées à l'audio.

Le mode Image ne scanne que les images, mais son type de scan par contenu est un puissant comparateur approximatif qui peut
trouver des images similaires sans être exactement identiques.

Choisir un mode d'application change non seulement les types de scan disponibles dans le sélecteur en dessous, mais aussi
les options disponibles dans la boîte de dialogue **Plus d'options**. Ainsi, si vous voulez affiner votre scan, veillez
à ouvrir la boîte de dialogue **Plus d'options** **après** avoir choisi le mode de l'application.

Type de scan
------------

Ce sélecteur détermine le type de scan que nous allons faire. Voir :doc:`scan` pour plus de détails sur les types
de scan.

Liste des dossiers
------------------

Pour ajouter un dossier, cliquez sur le bouton **+**. Si vous avez déjà ajouté un dossier auparavant, un menu
contextuel listant les dossiers récemment ajoutés apparaîtra. Vous pouvez cliquer sur l'un
d'eux pour l'ajouter directement à votre liste. Si vous cliquez sur le premier élément du
menu, **Ajouter dossier...**, on vous demandera un dossier à ajouter. Si
vous n'avez jamais ajouté de dossier, aucun menu n'apparaîtra et on vous demandera directement
un nouveau dossier à ajouter. Vous pouvez y choisir plusieurs dossiers à la fois, chacun étant ajouté
comme une entrée distincte.

Une autre façon d'ajouter des dossiers à la liste est de les faire glisser dans la liste. Sous
Windows, un raccourci vers un dossier ajoute le dossier vers lequel il pointe, qu'il soit
choisi dans la boîte de dialogue de dossiers de Windows ou glissé dans la liste.

Pour retirer un dossier, sélectionnez le dossier à retirer et cliquez sur **-**. Si un sous-dossier est sélectionné quand
vous cliquez sur le bouton, le dossier sélectionné sera mis dans l'état **Exclu** (voir plus bas) au lieu
d'être retiré.

États des dossiers
------------------

Chaque dossier peut être dans l'un de ces 3 états :

**Normal :**
    Les doublons trouvés dans ce dossier peuvent être supprimés.
**Référence :**
    Les doublons trouvés dans ce dossier **ne peuvent pas** être supprimés. Les fichiers de ce dossier ne peuvent
    se trouver qu'en position de **référence** dans le groupe de doublons. Si plusieurs fichiers de dossiers de référence
    se retrouvent dans le même groupe de doublons, un seul sera conservé. Les autres seront retirés
    du groupe.
**Exclu :**
    Les fichiers de ce dossier ne seront pas inclus dans le scan.

L'état par défaut d'un dossier est, bien sûr, **Normal**. Vous pouvez utiliser l'état **Référence** pour un
dossier si vous voulez être sûr de ne supprimer aucun de ses fichiers.

Quand vous définissez l'état d'un dossier, tous ses sous-dossiers héritent automatiquement de cet
état, sauf si vous définissez explicitement l'état d'un sous-dossier.

Pour modifier plusieurs dossiers à la fois, utilisez Ctrl-clic pour sélectionner des lignes individuelles ou Maj-clic pour
sélectionner une plage, comme dans la fenêtre des résultats. Cliquez sur la cellule Type de n'importe quelle ligne sélectionnée et
choisissez Normal, Référence ou Exclu. Le choix s'applique à chaque dossier sélectionné, tandis que la
sélection et les dossiers dépliés restent en place.

Par exemple, laissez Albums sur Normal, dépliez-le, sélectionnez uniquement ses sous-dossiers d'artistes, puis
choisissez Référence. Albums reste Normal et les sous-dossiers plus profonds des artistes héritent de Référence.
Si un dossier parent et son enfant sont tous deux sélectionnés, les deux reçoivent l'état choisi. Changer l'état d'un parent
réinitialise toujours les états particuliers de ses descendants selon les règles d'héritage habituelles.

Les dossiers de référence sont affichés en bleu et les dossiers exclus en rouge. Un dossier normal ayant quelque part en dessous un sous-dossier
mis sur **Référence** ou **Exclu** est affiché en orange, afin qu'un état défini profondément dans
un dossier replié ne passe pas inaperçu. Les dossiers exclus par la liste d'exclusion ne comptent pas.

Dossiers liés
-------------

Un dossier peut aussi être atteint par des liens vers lui : des liens symboliques ou, sous Windows, des jonctions.
dupeGuru ne liste un tel dossier et ses fichiers qu'une seule fois ; ils ne sont donc jamais des doublons
d'eux-mêmes, même si vous ajoutez à la liste à la fois le dossier et un lien vers lui.

Les liens ont leur propre état. Si un lien vers un dossier est mis sur **Référence**, ce qui est scanné dans
ce dossier est protégé, même si le dossier lui-même est mis sur **Normal**. En revanche, si un dossier est mis sur
**Exclu**, il est quand même scanné par un lien qui ne l'est pas. Pour le laisser hors du scan, excluez aussi
les liens vers lui.

Un :ref:`scan des dossiers <folders-scan>` ne suit pas les liens qu'il trouve dans vos dossiers, seulement ceux
que vous ajoutez vous-même à la liste.

Scan
----

Quand vous êtes prêt, cliquez sur le bouton **Scan** pour lancer le scan. Quand il est terminé,
les :doc:`results` vous seront présentés.
