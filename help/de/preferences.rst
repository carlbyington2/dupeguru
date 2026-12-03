Einstellungen
=============

**Folgende Tags scannen:**
    Wenn Sie den Scantyp **Tags** verwenden, können Sie die Tags auswählen, die für den Vergleich
    verwendet werden.

**Wortgewichtung:**
    Siehe :ref:`word-weighting`.

**Gleiche ähnliche Wörter ab:**
    Siehe :ref:`similarity-matching`.

**Gleiche Bilder mit unterschiedlicher Auflösung ab:**
    Wenn Sie dieses Kästchen aktivieren, dürfen Bilder mit unterschiedlichen Abmessungen in derselben
    Duplikatgruppe stehen.

**Gleiche Bilder mit unterschiedlicher Drehung ab:**
    Wenn Sie dieses Kästchen aktivieren, dürfen unterschiedlich gedrehte Bilder in derselben
    Duplikatgruppe stehen.

.. _filter-hardness:

**Filter Empfindlichkeit:**
    Der Schwellenwert, ab dem zwei Dateien als Duplikate gelten. Ein niedrigerer Wert bedeutet mehr
    Duplikate. Die Bedeutung des Schwellenwerts hängt vom Scantyp ab (siehe :doc:`scan`).
    Funktioniert nur bei :ref:`wortbasierten <worded-scan>` Scans und bei Scans nach
    :ref:`Bildblöcken <picture-blocks-scan>`.

**Dateitypen dürfen gemischt werden:**
    Wenn Sie dieses Kästchen aktivieren, dürfen Duplikatgruppen Dateien mit unterschiedlichen
    Erweiterungen enthalten. Wenn Sie es nicht aktivieren, dann eben nicht!

**Ignoriere Duplikate mit Hardlinks auf dieselbe Datei:**
    Wenn diese Option aktiviert ist, prüft dupeGuru, ob Duplikate auf denselben `Inode`_ verweisen.
    Ist das der Fall, werden sie nicht als Duplikate betrachtet. (Nur für OS X und Linux)

**Nutze reguläre Ausdrücke beim Filtern:**
    Wenn Sie dieses Kästchen aktivieren, behandelt die Filterfunktion Ihre Filteranfrage als
    **regulären Ausdruck**. Sie zu erklären, würde den Rahmen dieses Dokuments sprengen. Ein guter
    Ausgangspunkt, um sie zu lernen, ist `regular-expressions.info`_.

**Entferne leere Ordner beim Löschen oder Verschieben:**
    Wenn diese Option aktiviert ist, werden Ordner gelöscht, nachdem eine Datei gelöscht oder
    verschoben wurde und der Ordner leer ist.

**Dateien partiell hashen die größer sind als:**
    Wird nur von den Scantypen **Inhalt** und **Ordner** verwendet. Dateien, die größer als diese
    Größe sind, werden zunächst anhand von Stichproben verglichen, die an einigen Stellen in ihnen
    entnommen werden, sodass Dateien, die sich dort unterscheiden, nie vollständig gelesen werden.
    Das spart bei großen Dateien gleicher Größe Zeit. Dateien, deren Stichproben übereinstimmen,
    werden trotzdem vollständig verglichen.

**Kopieren und Verschieben:**
    Legt fest, wie sich die Operationen Kopieren und Verschieben (im Menü Aktionen) verhalten.

* **Direkt ins Ziel:** Alle Dateien werden direkt in das ausgewählte Ziel gelegt, ohne jeglichen
  Versuch, den Quellpfad nachzubilden.
* **Relativen Pfad neu erstellen:** Der Pfad der Quelldatei wird im Zielordner bis zur
  Stammauswahl im Verzeichnisbereich nachgebildet. Wenn Sie zum Beispiel
  ``/Users/foobar/SomeFolder`` zu Ihrem Verzeichnisbereich hinzugefügt haben und
  ``/Users/foobar/SomeFolder/SubFolder/SomeFile.ext`` in das Ziel
  ``/Users/foobar/MyDestination`` verschieben, lautet das endgültige Ziel der Datei
  ``/Users/foobar/MyDestination/SubFolder`` (``SomeFolder`` wurde im endgültigen Ziel aus dem
  Quellpfad entfernt).
* **Absoluten Pfad neu erstellen:** Der Pfad der Quelldatei wird im Zielordner vollständig
  nachgebildet. Wenn Sie zum Beispiel ``/Users/foobar/SomeFolder/SubFolder/SomeFile.ext`` in das
  Ziel ``/Users/foobar/MyDestination`` verschieben, lautet das endgültige Ziel der Datei
  ``/Users/foobar/MyDestination/Users/foobar/SomeFolder/SubFolder``.

In allen Fällen behandelt dupeGuru Namenskonflikte elegant, indem es dem Ziel-Dateinamen eine Zahl
voranstellt, wenn der Dateiname im Ziel bereits existiert.

**Eigener Befehl:**
    Diese Einstellung bestimmt den Befehl, der von der Aktion "Eigenen Befehl ausführen" aufgerufen
    wird. Über diese Aktion können Sie jede externe Anwendung aufrufen. Das kann nützlich sein, wenn
    Sie zum Beispiel ein gutes Vergleichsprogramm installiert haben.

Das Format des Befehls ist dasselbe, das Sie in der Befehlszeile schreiben würden, außer dass es
2 Platzhalter gibt: **%d** und **%r**. Diese Platzhalter werden durch den Pfad des ausgewählten
Duplikats (%d) und den Pfad der Referenzdatei des ausgewählten Duplikats (%r) ersetzt.

Wenn der Pfad zu Ihrer ausführbaren Datei Leerzeichen enthält, sollten Sie ihn in "" Anführungszeichen
setzen. Sie sollten auch die Platzhalter in Anführungszeichen setzen, da die Pfade zu Duplikaten und
Referenzen sehr wahrscheinlich Leerzeichen enthalten. Hier ist ein Beispiel für einen eigenen
Befehl::

    "C:\Program Files\SuperDiffProg\SuperDiffProg.exe" "%d" "%r"

Tastenkombinationen
-------------------

**Ansicht-->Tastenkombinationen...** listet jede Aktion mit ihrer Tastenkombination und ihrer
Standard-Tastenkombination auf. Klicken Sie auf eine Tastenkombination und drücken Sie die Tasten,
um der Aktion eine andere zuzuweisen; **Auswahl leeren** lässt die ausgewählte Aktion ohne
Tastenkombination, und **Alle auf Standard zurücksetzen** stellt alle Standardwerte wieder her.
dupeGuru lehnt zwei Aktionen mit derselben Tastenkombination ab und merkt sich die Änderungen für
das nächste Mal.

.. _Inode: http://en.wikipedia.org/wiki/Inode
.. _regular-expressions.info: http://www.regular-expressions.info
