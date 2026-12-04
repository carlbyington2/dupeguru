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

Das Format des Befehls ist dasselbe wie das, was Sie in die Befehlszeile schreiben würden, außer dass es
2 Platzhalter gibt: **%d** und **%r**. Diese Platzhalter werden durch den Pfad des
ausgewählten Duplikats (%d) und den Pfad der Referenzdatei des ausgewählten Duplikats (%r) ersetzt.

Wenn der Pfad zu Ihrem Programm Leerzeichen enthält, sollten Sie ihn in "" Anführungszeichen setzen. Sie
sollten auch die Platzhalter in Anführungszeichen setzen, da die Pfade zu Duplikaten und Referenzen sehr wahrscheinlich
Leerzeichen enthalten. Hier ist ein Beispiel für einen eigenen Befehl::

    "C:\Program Files\SuperDiffProg\SuperDiffProg.exe" "%d" "%r"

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
