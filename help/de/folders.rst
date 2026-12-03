Ordnerauswahl
=============

Das erste Fenster, das Sie beim Start von dupeGuru sehen, ist das Fenster zur Ordnerauswahl. Dieses
Fenster enthält die grundlegenden Angaben, die dupeGuru zum Starten eines Scans benötigt:

* Eine Auswahl des Anwendungsmodus
* Eine Auswahl des Scantyps
* Die zu durchsuchenden Ordner

Anwendungsmodus
---------------

dupeGuru hat drei Hauptmodi: Standard, Musik und Bild.

Standard ist für jede Art von Dateien gedacht. Das macht diesen Modus zum vielseitigsten, aber ihm
fehlen die spezialisierten Funktionen der anderen Modi.

Der Musik-Modus durchsucht nur Musikdateien, unterstützt dafür aber den Vergleich von Tags, und sein
Ergebnisfenster hat viele informative Spalten rund um Audio.

Der Bild-Modus durchsucht nur Bilder, aber sein Scantyp für Inhalte ist ein leistungsfähiger
unscharfer Vergleich, der Bilder finden kann, die ähnlich, aber nicht genau gleich sind.

Die Wahl eines Anwendungsmodus ändert nicht nur die verfügbaren Scantypen in der Auswahl darunter,
sondern auch die verfügbaren Optionen im Einstellungsfenster. Wenn Sie Ihren Scan also genau
einstellen möchten, öffnen Sie das Einstellungsfenster unbedingt **nachdem** Sie den
Anwendungsmodus ausgewählt haben.

Scantyp
-------

Diese Auswahl bestimmt, welche Art von Scan durchgeführt wird. Siehe :doc:`scan` für Details zu den
Scantypen.

Ordnerliste
-----------

Um einen Ordner hinzuzufügen, klicken Sie auf die Schaltfläche **+**. Wenn Sie schon einmal einen
Ordner hinzugefügt haben, erscheint ein Popup-Menü mit einer Liste der zuletzt hinzugefügten
Ordner. Sie können auf einen davon klicken, um ihn direkt zu Ihrer Liste hinzuzufügen. Wenn Sie
auf den ersten Eintrag des Popup-Menüs klicken, **Neuen Ordner hinzufügen...**, werden Sie nach
einem hinzuzufügenden Ordner gefragt. Wenn Sie noch nie einen Ordner hinzugefügt haben, erscheint
kein Menü, und Sie werden direkt nach einem neuen Ordner gefragt. Dort können Sie mehrere Ordner
auf einmal auswählen, die jeweils als eigener Eintrag hinzugefügt werden.

Eine andere Möglichkeit, Ordner zur Liste hinzuzufügen, ist, sie in die Liste zu ziehen. Unter
Windows fügt eine Verknüpfung auf einen Ordner den Ordner hinzu, auf den sie verweist, egal ob sie
im Windows-Ordnerdialog ausgewählt oder hineingezogen wird.

Um einen Ordner zu entfernen, wählen Sie ihn aus und klicken Sie auf **-**. Wenn beim Klick auf die
Schaltfläche ein Unterordner ausgewählt ist, wird der ausgewählte Ordner in den Zustand
**Ausgeschlossen** versetzt (siehe unten), statt entfernt zu werden.

Ordnerzustände
--------------

Jeder Ordner kann sich in einem dieser 3 Zustände befinden:

**Normal:**
    In diesem Ordner gefundene Duplikate können gelöscht werden.
**Referenz:**
    In diesem Ordner gefundene Duplikate können **nicht** gelöscht werden. Dateien aus diesem Ordner
    können in der Duplikatgruppe nur an der **Referenz**-Position landen. Wenn mehr als eine Datei aus
    Referenzordnern in derselben Duplikatgruppe landet, wird nur eine behalten. Die anderen werden
    aus der Gruppe entfernt.
**Ausgeschlossen:**
    Dateien in diesem Verzeichnis werden nicht in den Scan einbezogen.

Der Standardzustand eines Ordners ist natürlich **Normal**. Sie können den Zustand **Referenz** für
einen Ordner verwenden, wenn Sie sicher sein wollen, dass Sie keine Datei daraus löschen.

Wenn Sie den Zustand eines Verzeichnisses festlegen, erben alle Unterordner dieses Ordners
automatisch diesen Zustand, sofern Sie den Zustand eines Unterordners nicht ausdrücklich festlegen.

Um mehrere Ordner auf einmal zu ändern, wählen Sie mit Strg-Klick einzelne Zeilen oder mit
Umschalt-Klick einen Bereich aus, genau wie im Ergebnisfenster. Klicken Sie auf die Zelle
Zustand einer beliebigen ausgewählten Zeile und wählen Sie Normal, Referenz oder Ausgeschlossen. Die
Auswahl gilt für jeden ausgewählten Ordner, während die Auswahl und die aufgeklappten Ordner
erhalten bleiben.

Lassen Sie zum Beispiel Alben auf Normal, klappen Sie den Ordner auf, wählen Sie nur seine
Interpreten-Unterordner aus und wählen Sie dann Referenz. Alben bleibt Normal, und die tieferen
Unterordner der Interpreten erben Referenz. Wenn ein übergeordneter Ordner und sein Unterordner
beide ausgewählt sind, erhalten beide den gewählten Zustand. Das Ändern des Zustands eines
übergeordneten Ordners setzt weiterhin die abweichenden Zustände seiner Nachkommen gemäß den
üblichen Vererbungsregeln zurück.

Referenzordner werden blau und ausgeschlossene rot angezeigt. Ein normaler Ordner, unter dem
irgendwo ein Unterordner auf **Referenz** oder **Ausgeschlossen** gesetzt ist, wird orange
angezeigt, damit ein tief in einem zugeklappten Ordner gesetzter Zustand nicht unbemerkt bleibt.
Durch die Ausschlussliste ausgeschlossene Ordner zählen nicht.

Scan
----

Wenn Sie bereit sind, klicken Sie auf die Schaltfläche **Suche starten**, um den Scanvorgang zu
beginnen. Wenn er abgeschlossen ist, werden Ihnen die :doc:`results` angezeigt.
