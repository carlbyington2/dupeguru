Duplikate neu priorisieren
==========================

dupeGuru versucht automatisch zu bestimmen, welches Duplikat in jeder Gruppe an die
Referenzposition kommen soll, aber manchmal liegt es falsch. In vielen Fällen hilft eine geschickte
Sortierung der Duplikate mit den Optionen "Zeige Delta-Werte" und "Nur Duplikate anzeigen" zusammen
mit der Aktion "Mache Auswahl zur Referenz", aber manchmal ist eine leistungsfähigere Option nötig.
Hier kommt der Dialog zur Neupriorisierung ins Spiel. Sie können ihn über den Eintrag
"Re-priorisiere Ergebnisse..." im Menü "Aktionen" aufrufen.

In diesem Dialog können Sie Kriterien auswählen, nach denen in jeder Duplikatgruppe ein
Referenzduplikat bestimmt wird. Die Liste der verfügbaren Kriterien befindet sich links, und die
Liste der von Ihnen ausgewählten Kriterien rechts.

Ein Kriterium ist eine Kategorie, gefolgt von einem Argument. Zum Beispiel bedeutet "Größe (Höchste)",
dass das Duplikat mit der größten Größe gewinnt. "Ordner (/irgendein/Ordner)" bedeutet, dass
Duplikate in diesem Ordner gewinnen. Um der rechten Liste ein Kriterium hinzuzufügen, wählen Sie
zuerst eine Kategorie im Kombinationsfeld, dann ein Unterargument in der Liste darunter, und
klicken Sie dann auf die Schaltfläche mit dem nach rechts zeigenden Pfeil.

Für die Kategorie "Ordner" zeigt die Liste, wie viele Dateien der Ergebnisse sich in jedem Ordner
befinden, und ein Klick auf eine Spaltenüberschrift sortiert die Liste nach dieser Spalte. Mit
"Dateien in Unterordnern einbeziehen" schließt die Anzahl eines Ordners die Dateien in seinen
Unterordnern ein, für die sein Kriterium ebenfalls gilt. Mit "Fenstergröße automatisch anpassen,
wenn "Ordner" ausgewählt wird" vergrößert sich der Dialog innerhalb des Bildschirms so, dass die
ganze Liste sichtbar ist, und kehrt zu seiner Standardgröße zurück, wenn eine andere Kategorie
ausgewählt wird. Die Breite, die Sie der Spalte "Anzahl der Dateien" durch Ziehen ihres Randes
geben, wird gespeichert. Die Ordnerliste wird nicht breiter als ihre Spalten: Wenn Sie den Dialog
weiter verbreitern, wird die Liste rechts breiter.

Die Reihenfolge der Liste rechts ist wichtig (Sie können Einträge per Drag & Drop umsortieren).
Bei der Wahl eines Duplikats für die Referenzposition wird das erste Kriterium verwendet. Bei
Gleichstand wird das zweite Kriterium verwendet und so weiter. Wenn Ihre Argumente zum Beispiel
"Größe (Höchste)" und dann "Dateiname (Endet nicht mit einer Zahl)" sind, wird als Referenzdatei
einer Gruppe die größte Datei gewählt, und wenn zwei oder mehr Dateien die gleiche Größe haben,
wird diejenige verwendet, deren Dateiname nicht mit einer Zahl endet. Wenn alle Kriterien zu einem
Gleichstand führen, wird die Reihenfolge verwendet, in der die Duplikate zuvor in der Gruppe
standen.
