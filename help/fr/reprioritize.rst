Re-prioriser les doublons
=========================

dupeGuru essaie de déterminer automatiquement quel doublon doit occuper la position de référence de
chaque groupe, mais il se trompe parfois. Dans bien des cas, un tri astucieux des doublons avec les
options « Delta » et « Dupliqués seulement », combiné à l'action « Transformer les fichiers
sélectionnés en références », fait l'affaire, mais il faut parfois une option plus puissante. C'est
là qu'intervient la boîte de dialogue de re-priorisation. Vous pouvez l'ouvrir avec l'élément
« Re-prioriser les résultats... » du menu « Actions ».

Cette boîte de dialogue vous permet de sélectionner des critères selon lesquels un doublon de
référence sera choisi dans chaque groupe. La liste des critères disponibles se trouve à gauche et la
liste des critères que vous avez sélectionnés à droite.

Un critère est une catégorie suivie d'un argument. Par exemple, « Taille (Plus grand) » signifie que
le doublon ayant la plus grande taille l'emportera. « Dossier (/un/dossier) » signifie que les
doublons de ce dossier l'emporteront. Pour ajouter un critère à la liste de droite, sélectionnez
d'abord une catégorie dans la liste déroulante, puis un sous-argument dans la liste en dessous, et
cliquez enfin sur le bouton en forme de flèche pointant vers la droite.

Pour la catégorie « Dossier », la liste indique combien de fichiers des résultats se trouvent dans
chaque dossier, et un clic sur l'en-tête d'une colonne trie la liste selon cette colonne. Avec
« Inclure les fichiers des sous-dossiers », le nombre d'un dossier inclut les fichiers de ses
sous-dossiers, auxquels son critère s'applique également. Avec « Ajuster automatiquement la taille
de la fenêtre lorsque "Dossier" est sélectionné », la boîte de dialogue s'agrandit pour afficher
toute la liste, dans les limites de l'écran, et revient à sa taille par défaut lorsqu'une autre
catégorie est sélectionnée. La largeur que vous donnez à la colonne « Nombre de fichiers » en
faisant glisser son bord est mémorisée. La liste des dossiers ne s'élargit pas au-delà de ses
colonnes : élargir davantage la boîte de dialogue élargit la liste de droite.

L'ordre de la liste de droite est important (vous pouvez réorganiser les éléments par
glisser-déposer). Pour choisir un doublon en position de référence, le premier critère est utilisé.
En cas d'égalité, le deuxième critère est utilisé, et ainsi de suite. Par exemple, si vos arguments
sont « Taille (Plus grand) » puis « Nom de fichier (Pas de chiffres à la fin) », le fichier de
référence choisi dans un groupe sera le plus gros fichier et, si deux fichiers ou plus ont la même
taille, celui dont le nom ne se termine pas par un chiffre sera utilisé. Lorsque tous les critères
aboutissent à une égalité, c'est l'ordre dans lequel les doublons se trouvaient auparavant dans le
groupe qui est utilisé.
