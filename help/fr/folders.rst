Sélection des dossiers
======================

La première fenêtre que vous voyez au lancement de dupeGuru est la fenêtre de sélection des
dossiers. Cette fenêtre contient les informations de base dont dupeGuru a besoin pour lancer un
scan :

* Une sélection du mode de l'application
* Une sélection du type de scan
* Les dossiers à scanner

Mode de l'application
---------------------

dupeGuru a trois modes principaux : Standard, Musique et Image.

Le mode Standard convient à tout type de fichiers. C'est donc le mode le plus polyvalent, mais il
lui manque les fonctionnalités spécialisées des autres modes.

Le mode Musique ne scanne que les fichiers musicaux, mais il permet la comparaison des tags et sa
fenêtre de résultats comporte de nombreuses colonnes d'information liées à l'audio.

Le mode Image ne scanne que les images, mais son type de scan par contenu est un puissant outil de
comparaison approximative capable de trouver des images similaires sans être exactement identiques.

Le choix d'un mode de l'application modifie non seulement les types de scan disponibles dans le
sélecteur en dessous, mais aussi les options disponibles dans le panneau des préférences. Si vous
voulez affiner votre scan, veillez donc à ouvrir le panneau des préférences **après** avoir
sélectionné le mode de l'application.

Type de scan
------------

Ce sélecteur détermine le type de scan qui sera effectué. Voir :doc:`scan` pour plus de détails sur
les types de scan.

Liste des dossiers
------------------

Pour ajouter un dossier, cliquez sur le bouton **+**. Si vous avez déjà ajouté un dossier
auparavant, un menu contextuel s'affiche avec la liste des derniers dossiers ajoutés. Vous pouvez
cliquer sur l'un d'eux pour l'ajouter directement à votre liste. Si vous cliquez sur le premier
élément du menu, **Ajouter un nouveau dossier...**, il vous sera demandé de choisir un dossier à
ajouter. Si vous n'avez jamais ajouté de dossier, aucun menu ne s'affiche et il vous est
directement demandé de choisir un nouveau dossier. Vous pouvez y choisir plusieurs dossiers à la
fois, chacun étant ajouté comme une entrée distincte.

Une autre façon d'ajouter des dossiers à la liste est de les faire glisser dans la liste. Sous
Windows, un raccourci vers un dossier ajoute le dossier vers lequel il pointe, qu'il soit choisi
dans la boîte de dialogue de dossiers de Windows ou glissé dans la liste.

Pour retirer un dossier, sélectionnez-le et cliquez sur **-**. Si un sous-dossier est sélectionné
lorsque vous cliquez sur le bouton, le dossier sélectionné passe à l'état **Exclu** (voir
ci-dessous) au lieu d'être retiré.

États des dossiers
------------------

Chaque dossier peut être dans l'un de ces 3 états :

**Normal :**
    Les doublons trouvés dans ce dossier peuvent être supprimés.
**Référence :**
    Les doublons trouvés dans ce dossier **ne peuvent pas** être supprimés. Les fichiers de ce
    dossier ne peuvent se retrouver qu'en position de **référence** dans le groupe de doublons. Si
    plusieurs fichiers de dossiers de référence se retrouvent dans le même groupe de doublons, un
    seul sera conservé. Les autres seront retirés du groupe.
**Exclu :**
    Les fichiers de ce répertoire ne seront pas inclus dans le scan.

L'état par défaut d'un dossier est, bien sûr, **Normal**. Vous pouvez utiliser l'état **Référence**
pour un dossier si vous voulez être sûr de ne supprimer aucun de ses fichiers.

Lorsque vous définissez l'état d'un répertoire, tous les sous-dossiers de ce dossier héritent
automatiquement de cet état, à moins que vous ne définissiez explicitement l'état d'un sous-dossier.

Pour modifier plusieurs dossiers à la fois, utilisez Ctrl-clic pour sélectionner des lignes
individuelles ou Maj-clic pour sélectionner une plage, comme dans la fenêtre des résultats. Cliquez
sur la cellule Type de n'importe quelle ligne sélectionnée et choisissez Normal, Référence ou Exclu.
Le choix s'applique à chaque dossier sélectionné, tandis que la sélection et les dossiers dépliés
restent en place.

Par exemple, laissez Albums à l'état Normal, dépliez-le, sélectionnez uniquement ses sous-dossiers
d'artistes, puis choisissez Référence. Albums reste Normal et les sous-dossiers plus profonds des
artistes héritent de Référence. Si un parent et son enfant sont tous deux sélectionnés, ils reçoivent
tous deux l'état choisi. Modifier l'état d'un parent réinitialise toujours les états personnalisés
de ses descendants selon les règles d'héritage habituelles.

Les dossiers de référence sont affichés en bleu et les dossiers exclus en rouge. Un dossier normal
ayant quelque part en dessous un sous-dossier à l'état **Référence** ou **Exclu** est affiché en
orange, afin qu'un état défini profondément dans un dossier replié ne passe pas inaperçu. Les
dossiers exclus par la liste d'exclusion ne comptent pas.

Scan
----

Lorsque vous êtes prêt, cliquez sur le bouton **Scan** pour lancer le processus de scan. Une fois
terminé, les :doc:`results` vous seront présentés.
