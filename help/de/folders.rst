Ordnerauswahl
=============

Das erste Fenster, das Sie nach dem Start von dupeGuru sehen, ist das Fenster zur Ordnerauswahl. Dieses Fenster
enthält die grundlegenden Eingaben, die dupeGuru zum Starten eines Scans benötigt:

* Eine Auswahl des Anwendungsmodus
* Eine Auswahl des Scantyps
* Die zu durchsuchenden Ordner

Anwendungsmodus
---------------

dupeGuru hat drei Hauptmodi: Standard, Musik und Bild.

Standard ist für alle Arten von Dateien gedacht. Damit ist dieser Modus der vielseitigste, ihm fehlen jedoch
die speziellen Funktionen der anderen Modi.

Der Modus Musik durchsucht nur Musikdateien, unterstützt aber den Vergleich von Tags, und sein Ergebnisfenster hat viele
Informationsspalten rund um Audio.

Der Modus Bild durchsucht nur Bilder, aber sein Scantyp für Inhalte ist ein leistungsfähiger unscharfer Vergleich, der
Bilder finden kann, die ähnlich, aber nicht genau gleich sind.

Die Wahl eines Anwendungsmodus ändert nicht nur die verfügbaren Scantypen in der Auswahl darunter, sondern auch
die verfügbaren Optionen im Dialog **Optionen**. Wenn Sie Ihren Scan also feinabstimmen möchten, öffnen Sie
den Dialog **Optionen** unbedingt **nachdem** Sie den Anwendungsmodus gewählt haben.

Scantyp
-------

Diese Auswahl bestimmt die Art des Scans, den wir durchführen. Siehe :doc:`scan` für Details zu den
Scantypen.

Ordnerliste
-----------

Um einen Ordner hinzuzufügen, klicken Sie auf die Schaltfläche **+**. Wenn Sie bereits einmal einen Ordner hinzugefügt haben, erscheint
ein Popup-Menü mit einer Liste der zuletzt hinzugefügten Ordner. Sie können auf einen davon
klicken, um ihn direkt zu Ihrer Liste hinzuzufügen. Wenn Sie auf den ersten Eintrag des
Popup-Menüs, **Ordner hinzufügen...**, klicken, werden Sie nach einem hinzuzufügenden Ordner gefragt. Wenn
Sie noch nie einen Ordner hinzugefügt haben, erscheint kein Menü, und Sie werden direkt nach
einem neuen Ordner gefragt. Dort können Sie mehrere Ordner auf einmal auswählen; jeder wird
als eigener Eintrag hinzugefügt.

Eine andere Möglichkeit, Ordner zur Liste hinzuzufügen, ist, sie in die Liste zu ziehen. Unter
Windows fügt eine Verknüpfung zu einem Ordner den Ordner hinzu, auf den sie verweist, ob sie nun
im Windows-Ordnerdialog ausgewählt oder hineingezogen wird.

Um einen Ordner zu entfernen, wählen Sie ihn aus und klicken Sie auf **-**. Ist beim Klicken
ein Unterordner ausgewählt, wird der ausgewählte Ordner auf den Zustand **Ausgeschlossen** (siehe unten) gesetzt, statt
entfernt zu werden.

Ordnerzustände
--------------

Jeder Ordner kann sich in einem dieser 3 Zustände befinden:

**Normal:**
    Duplikate in diesem Ordner können gelöscht werden.
**Referenz:**
    Duplikate in diesem Ordner können **nicht** gelöscht werden. Dateien aus diesem Ordner können
    in der Duplikatgruppe nur an der **Referenz**-Position landen. Landen mehrere Dateien aus Referenzordnern
    in derselben Duplikatgruppe, wird nur eine davon behalten. Die anderen werden aus
    der Gruppe entfernt.
**Ausgeschlossen:**
    Dateien in diesem Verzeichnis werden nicht in den Scan einbezogen.

Der Standardzustand eines Ordners ist natürlich **Normal**. Sie können den Zustand **Referenz** für einen
Ordner verwenden, wenn Sie sicher sein wollen, dass Sie keine Datei daraus löschen.

Wenn Sie den Zustand eines Verzeichnisses festlegen, erben alle Unterordner diesen Zustand
automatisch, sofern Sie den Zustand eines Unterordners nicht ausdrücklich festlegen.

Um mehrere Ordner auf einmal zu ändern, wählen Sie mit Strg-Klick einzelne Zeilen oder mit Umschalt-Klick
einen Bereich aus, genau wie im Ergebnisfenster. Klicken Sie in die Zelle Zustand einer beliebigen ausgewählten Zeile und
wählen Sie Normal, Referenz oder Ausgeschlossen. Die Wahl gilt für jeden ausgewählten Ordner, während
die Auswahl und die aufgeklappten Ordner erhalten bleiben.

Lassen Sie zum Beispiel Albums auf Normal, klappen Sie ihn auf, wählen Sie nur seine Künstler-Unterordner aus und
wählen Sie dann Referenz. Albums bleibt Normal, und die tieferen Unterordner der Künstler erben Referenz.
Sind ein übergeordneter Ordner und sein Unterordner beide ausgewählt, erhalten beide den gewählten Zustand. Das Ändern des
Zustands eines übergeordneten Ordners setzt die Abweichungen seiner Nachfahren weiterhin nach den üblichen Vererbungsregeln zurück.

Referenzordner werden blau und ausgeschlossene rot angezeigt. Ein normaler Ordner, unter dem irgendwo ein Unterordner
auf **Referenz** oder **Ausgeschlossen** gesetzt ist, wird orange angezeigt, damit ein tief in
einem zugeklappten Ordner gesetzter Zustand nicht unbemerkt bleibt. Durch die Ausschlussliste ausgeschlossene Ordner zählen nicht.

Verknüpfte Ordner
-----------------

Ein Ordner kann auch über Links auf ihn erreichbar sein: symbolische Links oder, unter Windows,
Verzeichnisverbindungen. dupeGuru führt einen solchen Ordner und seine Dateien nur einmal auf. Sie sind also nie
Duplikate von sich selbst, auch wenn Sie sowohl den Ordner als auch einen Link auf ihn zur Liste hinzufügen.

Die Links haben einen eigenen Zustand. Wenn ein Link auf einen Ordner auf **Referenz** gesetzt ist, ist das, was in
diesem Ordner gescannt wird, geschützt, auch wenn der Ordner selbst auf **Normal** gesetzt ist. Ist ein Ordner
dagegen auf **Ausgeschlossen** gesetzt, wird er trotzdem über einen Link gescannt, der es nicht ist. Um ihn vom Scan
auszunehmen, schließen Sie auch die Links auf ihn aus.

Ein :ref:`Ordner-Scan <folders-scan>` folgt den Links, die er in Ihren Ordnern findet, nicht, sondern nur
denen, die Sie selbst zur Liste hinzufügen.

Scan
----

Wenn Sie bereit sind, klicken Sie auf die Schaltfläche **Suche starten**, um den Scanvorgang zu beginnen. Wenn er fertig ist,
werden Ihnen die :doc:`results` angezeigt.
