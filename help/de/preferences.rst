Einstellungen
=============

**Wortgewichtung:**
    Siehe :ref:`word-weighting`.

**Gleiche ähnliche Wörter ab:**
    Siehe :ref:`similarity-matching`.

**Dateitypen dürfen gemischt werden:**
    Wenn Sie dieses Kästchen ankreuzen, dürfen Duplikatgruppen Dateien mit unterschiedlichen Erweiterungen enthalten. Wenn
    Sie es nicht ankreuzen, dann eben nicht!

**Nutze reguläre Ausdrücke beim Filtern:**
    Wenn Sie dieses Kästchen ankreuzen, behandelt die Filterfunktion Ihre Filtereingabe als
    **regulären Ausdruck**. Diese zu erklären, würde den Rahmen dieses Dokuments sprengen. Ein guter Ort, um
    sie zu lernen, ist `regular-expressions.info`_.

**Entferne leere Ordner beim Löschen oder Verschieben:**
    Wenn diese Option aktiviert ist, werden Ordner gelöscht, nachdem eine Datei gelöscht oder verschoben wurde und der Ordner
    leer ist.

**Ignoriere Dateien kleiner als:**
    Wenn diese Option aktiviert ist, werden Dateien unterhalb dieser Grenze ignoriert.

**Ignoriere Dateien größer als:**
    Wenn diese Option aktiviert ist, werden Dateien oberhalb dieser Grenze ignoriert.

**Dateien partiell hashen die größer sind als:**
    Wird nur von den Scantypen **Inhalt** und **Ordner** verwendet. Dateien, die größer als diese Größe sind, werden zuerst
    anhand von Stichproben verglichen, die an einigen Stellen der Datei entnommen werden, sodass Dateien, die sich dort unterscheiden, nie
    vollständig gelesen werden. Das spart Zeit bei großen Dateien gleicher Größe. Dateien, deren Stichproben übereinstimmen, werden trotzdem
    vollständig verglichen.

**Ignoriere Duplikate mit Hardlinks auf dieselbe Datei:**
    Wenn diese Option aktiviert ist, prüft dupeGuru, ob Duplikate auf denselben
    `inode`_ verweisen. Ist das der Fall, werden sie nicht als Duplikate betrachtet. (Nur für OS X und Linux)

**Kopieren und Verschieben:**
    Legt fest, wie sich die Vorgänge Kopieren und Verschieben (im Menü Aktionen) verhalten.

* **Direkt ins Ziel:** Alle Dateien werden direkt in das ausgewählte Ziel geschickt, ohne
  zu versuchen, den Quellpfad überhaupt wiederherzustellen.
* **Relativen Pfad neu erstellen:** Der Pfad der Quelldatei wird im Zielordner bis
  zur Stammauswahl im Bereich Verzeichnisse neu erstellt. Wenn Sie zum Beispiel
  ``/Users/foobar/SomeFolder`` zu Ihrem Bereich Verzeichnisse hinzugefügt haben und
  ``/Users/foobar/SomeFolder/SubFolder/SomeFile.ext`` in das Ziel
  ``/Users/foobar/MyDestination`` verschieben, lautet das endgültige Ziel der Datei
  ``/Users/foobar/MyDestination/SubFolder`` (``SomeFolder`` wurde im endgültigen Ziel aus dem Quellpfad
  entfernt).
* **Absoluten Pfad neu erstellen:** Der Pfad der Quelldatei wird im Zielordner in
  voller Länge neu erstellt. Wenn Sie zum Beispiel ``/Users/foobar/SomeFolder/SubFolder/SomeFile.ext`` in das
  Ziel ``/Users/foobar/MyDestination`` verschieben, lautet das endgültige Ziel der Datei
  ``/Users/foobar/MyDestination/Users/foobar/SomeFolder/SubFolder``.

In allen Fällen geht dupeGuru elegant mit Namenskonflikten um, indem es dem Dateinamen im Ziel eine Zahl voranstellt,
wenn der Dateiname dort bereits existiert.

**Eigener Befehl:**
    Diese Einstellung legt den Befehl fest, der von der Aktion „Eigenen Befehl ausführen“
    aufgerufen wird. Über diese Aktion können Sie jede externe Anwendung aufrufen. Das kann nützlich sein, wenn
    Sie zum Beispiel ein gutes Diff-Programm installiert haben.

Schreiben Sie das auszuführende Programm, gefolgt von seinen Argumenten. Es gibt 2 Platzhalter: **%d** und
**%r**. Sie werden durch den Pfad des ausgewählten Duplikats (%d) und den Pfad der Referenzdatei des ausgewählten
Duplikats (%r) ersetzt.

Sind mehrere Dateien ausgewählt, wird der Befehl für jede von ihnen einmal ausgeführt, nacheinander. Sie können
dupeGuru währenddessen weiter benutzen. Um mehrere Dateipaare nebeneinander zu vergleichen, rufen Sie den Befehl für
jedes Paar einzeln auf. Wenn Sie dupeGuru beenden, bleibt das gerade laufende Programm geöffnet, aber der
Befehl wird für die übrigen Dateien nicht mehr ausgeführt.

Wenn der Pfad zu Ihrem Programm Leerzeichen enthält, sollten Sie ihn in "" Anführungszeichen setzen. Die
Platzhalter funktionieren mit und ohne Anführungszeichen, auch bei Pfaden mit Leerzeichen. Hier ist ein Beispiel
für einen eigenen Befehl::

    "C:\Program Files\SuperDiffProg\SuperDiffProg.exe" "%d" "%r"

dupeGuru führt das Programm selbst aus, ohne Shell. Pipes (``|``), Umleitungen (``>``), Variablen wie ``$HOME``
und ``~`` funktionieren im Befehl nicht. Wenn Sie sie brauchen, führen Sie eine Shell aus und übergeben Sie ihr die
Pfade als Argumente. Unter Linux und macOS sind sie in diesem Beispiel ``$1`` und ``$2``::

    sh -c 'diff "$1" "$2" > /tmp/diff.txt' sh %d %r

Schreiben Sie die Befehle unter Windows in ein PowerShell-Skript, in dem die Pfade ``$args[0]`` und
``$args[1]`` sind::

    powershell.exe -ExecutionPolicy Bypass -File "C:\Scripts\compare.ps1" "%d" "%r"

Schreiben Sie **%d** oder **%r** nicht in die Befehle, die eine Shell ausführt, zum Beispiel zwischen die
Anführungszeichen ``'`` des ersten Shell-Beispiels. Ein Dateiname kann Zeichen enthalten, die die Shell für Befehle
halten würde.

.. _filter-hardness:

**Filter Empfindlichkeit:**
    Der Schwellenwert, ab dem zwei Dateien als Duplikate gelten. Ein niedrigerer Wert bedeutet mehr
    Duplikate. Die Bedeutung des Schwellenwerts hängt vom Scantyp ab (siehe :doc:`scan`).
    Funktioniert nur bei :ref:`wortbasierten <worded-scan>` Scans und :ref:`Bildblöcke <picture-blocks-scan>`-Scans.

**Folgende Tags scannen:**
    Beim Scantyp **Tags** können Sie die Tags auswählen, die für den Vergleich verwendet werden.

**Gleiche Bilder mit unterschiedlicher Auflösung ab:**
    Wenn Sie dieses Kästchen ankreuzen, dürfen Bilder mit unterschiedlichen Abmessungen in derselben
    Duplikatgruppe sein.

**Gleiche Bilder mit unterschiedlicher Drehung ab:**
    Wenn Sie dieses Kästchen ankreuzen, dürfen Bilder mit unterschiedlicher Drehung in derselben
    Duplikatgruppe sein.

**Scangeschwindigkeit:**
    Hiermit wird gesteuert, wie stark Bilder vor dem Vergleich vorab verkleinert werden.

* **Genau (langsam):** keine Vorverkleinerung, verarbeitet Bilder in voller Auflösung
* **Ausgewogen (empfohlen):** Vorverkleinerung auf 450px — guter Kompromiss zwischen Genauigkeit und Geschwindigkeit
* **Turbo:** Vorverkleinerung auf 150px — am schnellsten, geeignet für große Sammlungen

Tastenkombinationen
-------------------

**Ansicht-->Tastenkombinationen...** listet jede Aktion mit ihrer Tastenkombination und ihrer Standardbelegung auf. Klicken Sie
auf eine Tastenkombination und drücken Sie die Tasten, um der Aktion eine andere zuzuweisen; **Auswahl leeren** lässt die
ausgewählte Aktion ohne Tastenkombination, und **Alle auf Standard zurücksetzen** stellt alle Standardbelegungen wieder her. dupeGuru
lehnt zwei Aktionen mit derselben Tastenkombination ab und merkt sich die Änderungen für das nächste Mal.

.. _inode: http://en.wikipedia.org/wiki/Inode
.. _regular-expressions.info: http://www.regular-expressions.info
