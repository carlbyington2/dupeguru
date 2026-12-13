Re-prioriser les doublons
=========================

dupeGuru essaie de déterminer automatiquement quel doublon doit occuper la position de référence de chaque groupe,
mais il se trompe parfois. Dans bien des cas, un tri astucieux des doublons avec les options « Delta »
et « Dupliqués seulement », associé à l'action « Transformer les fichiers sélectionnés en références », fait l'affaire,
mais une option plus puissante est parfois nécessaire. C'est là qu'intervient la boîte de dialogue « Re-prioriser les doublons ».
Vous pouvez l'ouvrir via l'élément « Re-prioriser les résultats... » du menu « Actions ».

Cette boîte de dialogue vous permet de choisir des critères selon lesquels un doublon de référence sera choisi dans
chaque groupe de doublons. La liste des critères disponibles est à gauche et la liste des critères que vous avez
choisis est à droite.

Un critère est une catégorie suivie d'un argument. Par exemple, « Taille (Plus grand) » signifie que le doublon
le plus gros l'emportera. « Dossier (/un/dossier) » signifie que les doublons de ce dossier l'emporteront. Pour ajouter
un critère à la liste de droite, choisissez d'abord une catégorie dans la liste déroulante, puis un
sous-argument dans la liste en dessous, puis cliquez sur le bouton en forme de flèche pointant vers la droite.

Pour la catégorie « Dossier », la liste indique combien de fichiers des résultats se trouvent dans chaque dossier, et
cliquer sur un en-tête de colonne trie la liste selon cette colonne. Avec « Inclure les fichiers des sous-dossiers », le
décompte d'un dossier inclut les fichiers de ses sous-dossiers, auxquels son critère s'applique aussi. Avec
« Ajuster automatiquement la taille de la fenêtre lorsque "Dossier" est sélectionné », la boîte de dialogue s'agrandit pour montrer toute la liste, dans les limites de
l'écran, et revient à sa taille par défaut quand une autre catégorie est choisie. La largeur que vous donnez à la
colonne « Nombre de fichiers » en faisant glisser son bord est mémorisée. La liste des dossiers ne s'élargit pas au-delà de ses
colonnes : élargir davantage la boîte de dialogue élargit la liste de droite.

L'ordre de la liste de droite est important (vous pouvez réordonner les éléments par glisser-déposer). Pour
choisir un doublon pour la position de référence, le premier critère est utilisé. En cas d'égalité, le deuxième
critère est utilisé, et ainsi de suite. Par exemple, si vos arguments sont « Taille (Plus grand) » puis
« Nom de fichier (Pas de chiffres à la fin) », le fichier de référence choisi dans un groupe sera
le plus gros fichier, et si deux fichiers ou plus ont la même taille, celui dont le nom de fichier
ne se termine pas par un chiffre sera utilisé. Quand tous les critères aboutissent à une égalité, l'ordre dans lequel les doublons
se trouvaient auparavant dans le groupe sera utilisé.

Les critères ordonnent aussi le reste de chaque groupe : les doublons situés sous la référence sont
listés dans le même ordre.

Trier les doublons dans les groupes
-----------------------------------

Pour changer l'ordre des doublons de chaque groupe sans changer sa référence, utilisez « Trier les
doublons dans les groupes » du menu « Voir ». Sa boîte de dialogue prend les critères de la même
manière. Les groupes que le filtre masque sont triés aussi, puisque seul l'ordre d'affichage des
fichiers change.

Par défaut, les doublons sont triés une seule fois : le prochain scan ou la prochaine
re-priorisation impose son propre ordre. Avec « Conserver cet ordre » coché, ils sont triés à
nouveau après chaque scan, re-priorisation, chargement de résultats et changement de référence,
jusqu'à la fermeture de dupeGuru ou jusqu'à ce que la boîte de dialogue soit de nouveau utilisée
avec la case décochée. La boîte de dialogue s'ouvre sur l'ordre conservé, s'il y en a un.
