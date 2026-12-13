Duplikate neu priorisieren
==========================

dupeGuru versucht automatisch zu bestimmen, welches Duplikat in jeder Gruppe an die Referenzposition
gehört, aber manchmal liegt es falsch. In vielen Fällen hilft geschicktes Sortieren mit den Optionen „Zeige Delta-Werte“
und „Nur Duplikate anzeigen“ zusammen mit der Aktion „Mache Auswahl zur Referenz“,
aber manchmal wird eine leistungsfähigere Option benötigt. Hier kommt der Dialog „Re-priorisiere Duplikate“
ins Spiel. Sie rufen ihn über den Eintrag „Re-priorisiere Ergebnisse...“ im Menü „Aktionen“ auf.

In diesem Dialog können Sie Kriterien auswählen, nach denen in jeder Duplikatgruppe ein Referenz-Duplikat
ausgewählt wird. Die Liste der verfügbaren Kriterien befindet sich links, die Liste der von Ihnen
ausgewählten Kriterien rechts.

Ein Kriterium ist eine Kategorie, gefolgt von einem Argument. Zum Beispiel bedeutet „Größe (Höchste)“, dass das Duplikat
mit der größten Größe gewinnt. „Ordner (/irgendein/Ordner)“ bedeutet, dass Duplikate in diesem Ordner gewinnen. Um ein
Kriterium zur rechten Liste hinzuzufügen, wählen Sie zuerst eine Kategorie im Kombinationsfeld, dann ein
Unterargument in der Liste darunter und klicken Sie dann auf die nach rechts zeigende Pfeilschaltfläche.

Für die Kategorie „Ordner“ zeigt die Liste, wie viele Dateien der Ergebnisse in jedem Ordner liegen, und
ein Klick auf einen Spaltenkopf sortiert die Liste nach dieser Spalte. Mit „Dateien in Unterordnern einbeziehen“ umfasst
die Anzahl eines Ordners auch die Dateien in seinen Unterordnern, für die sein Kriterium ebenfalls gilt. Mit
„Fenstergröße automatisch anpassen, wenn "Ordner" ausgewählt wird“ wächst der Dialog, um die ganze Liste anzuzeigen, innerhalb des
Bildschirms, und kehrt zu seiner Standardgröße zurück, wenn eine andere Kategorie ausgewählt wird. Die Breite, die Sie der
Spalte „Anzahl der Dateien“ durch Ziehen ihres Randes geben, wird gespeichert. Die Ordnerliste wird nicht breiter als ihre
Spalten: Wird der Dialog weiter verbreitert, wird die Liste rechts breiter.

Die Reihenfolge der Liste rechts ist wichtig (Sie können die Einträge per Drag & Drop umordnen). Bei der
Auswahl eines Duplikats für die Referenzposition wird das erste Kriterium verwendet. Bei Gleichstand wird das zweite
Kriterium verwendet und so weiter. Wenn Ihre Argumente zum Beispiel „Größe (Höchste)“ und dann
„Dateiname (Endet nicht mit einer Zahl)“ sind, wird als Referenzdatei einer Gruppe
die größte Datei gewählt, und wenn zwei oder mehr Dateien dieselbe Größe haben, diejenige, deren Dateiname
nicht mit einer Zahl endet. Wenn alle Kriterien zu einem Gleichstand führen, wird die Reihenfolge verwendet, in der die Duplikate
zuvor in der Gruppe standen.

Die Kriterien bestimmen auch die Reihenfolge im Rest jeder Gruppe: Die Duplikate unterhalb der
Referenz werden in derselben Reihenfolge aufgeführt.

Duplikate innerhalb der Gruppen sortieren
-----------------------------------------

Um die Reihenfolge der Duplikate in jeder Gruppe zu ändern, ohne ihre Referenz zu ändern, verwenden
Sie „Duplikate innerhalb der Gruppen sortieren“ im Menü „Ansicht“. Sein Dialog nimmt Kriterien auf
dieselbe Weise entgegen. Auch die Gruppen, die der Filter ausblendet, werden sortiert, da sich nur
die Reihenfolge ändert, in der die Dateien angezeigt werden.

Standardmäßig werden die Duplikate einmal sortiert: Beim nächsten Scan oder bei der nächsten
Neupriorisierung entsteht wieder deren eigene Reihenfolge. Ist „Diese Reihenfolge beibehalten“
angekreuzt, werden sie nach jedem Scan, jeder Neupriorisierung, jedem Laden von Ergebnissen und
jedem Wechsel der Referenz erneut sortiert, bis dupeGuru geschlossen oder der Dialog erneut mit
nicht angekreuztem Kästchen verwendet wird. Der Dialog öffnet sich mit der beibehaltenen
Reihenfolge, falls es eine gibt.
