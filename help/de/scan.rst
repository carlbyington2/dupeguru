Der Scanvorgang
===============

.. contents::

dupeGuru hat 3 grundlegende Scanmethoden: :ref:`worded-scan` und :ref:`contents-scan` und
:ref:`Bildblöcke <picture-blocks-scan>`. Die ersten beiden Typen sind für die Modi Standard und
Musik, der letzte für den Bild-Modus. Der Scanvorgang wird über das
:doc:`Einstellungsfenster <preferences>` konfiguriert.

.. _worded-scan:

Wortbasierte Scans
------------------

Wortbasierte Scans extrahieren aus jeder Datei eine Zeichenkette und zerlegen sie in Wörter. Die
Zeichenkette kann aus zwei verschiedenen Quellen stammen: **Dateiname** oder **Tags** (nur im
Musik-Modus).

Wenn unsere Quelle Musik-Tags sind, müssen wir wählen, welche Tags verwendet werden. Wenn wir zum
Beispiel die Tags *Interpret* und *Titel* analysieren, erhalten wir Zeichenketten wie
"The White Stripes - Seven Nation Army".

Wörter werden an Leerzeichen getrennt, wobei alle Satzzeichen entfernt werden (manche werden durch
Leerzeichen ersetzt, manche durch nichts) und alle Wörter in Kleinbuchstaben umgewandelt werden. Zum
Beispiel ergibt die Zeichenkette "This guy's song(remix)" die Wörter *this*, *guys*, *song* und
*remix*.

Sobald das erledigt ist, beginnt der eigentliche Scan. Duplikate zu finden ist nur eine Frage
davon, wie viele Wörter zwei gegebene Zeichenketten gemeinsam haben. Wenn die
:ref:`Filter Empfindlichkeit <filter-hardness>` zum Beispiel ``80`` beträgt, bedeutet das, dass
80 % der Wörter zweier Zeichenketten übereinstimmen müssen. Um den Übereinstimmungsprozentsatz zu
bestimmen, zählt dupeGuru zuerst die Gesamtzahl der Wörter in **beiden** Zeichenketten, zählt dann
die Anzahl der übereinstimmenden Wörter (jedes übereinstimmende Wort zählt doppelt) und teilt dann
die Anzahl der übereinstimmenden Wörter durch die Gesamtzahl der Wörter. Ist das Ergebnis größer als
oder gleich der Filter Empfindlichkeit, haben wir eine Duplikat-Übereinstimmung. Zum Beispiel haben
"a b c d" und "c d e" einen Übereinstimmungsprozentsatz von 57 (4 übereinstimmende Wörter,
7 Wörter insgesamt).

Bereiche
^^^^^^^^

Dateinamen von Liedern bestehen oft aus mehreren, unterschiedlichen Teilen, und das kann Probleme
verursachen. Nehmen wir zum Beispiel diese beiden Lieder: "Dolly Parton - I Will Always Love You"
und "Whitney Houston - I Will Always Love You". Es ist eindeutig nicht dasselbe Lied (sie stammen
von verschiedenen Interpreten), aber sie haben trotzdem eine Übereinstimmung von 71 %! Das bedeutet,
dass wir bei einer naiven Scanmethode diese Lieder als falsch positives Ergebnis erhalten würden,
sobald wir bei unserer Duplikatsuche etwas tiefer graben und den Schwellenwert ein wenig senken.

Deshalb gibt es das Konzept der "Bereiche". Bereiche werden durch Bindestriche (``-``) getrennt.
Wenn der Scantyp "Dateiname - Bereiche" gewählt ist, wird jeder Bereich einzeln verglichen. Unsere
endgültige Übereinstimmung ist dann der niedrigste Wert aller Bereiche. In unserem Beispiel hat der
Titel eine Übereinstimmung von 100 %, aber der Interpret von 0 %, was unsere endgültige
Übereinstimmung zu 0 macht.

Manchmal ist unsere Benennung von Liedern nicht völlig einheitlich, sodass wir am Ende
"The White Stripes - Seven Nation Army" und "Seven Nation Army - The White Stripes" haben können.
Deshalb gibt es den Scantyp "Dateiname - Bereiche (ohne Reihenfolge)". Bei diesem Scantyp werden
alle Bereiche miteinander verglichen, und der höchste Wert wird behalten. Die endgültige
Übereinstimmung ist dann der niedrigste dieser Werte. In unserem Fall beträgt die endgültige
Übereinstimmung 100.

Hinweis: Jeder Bereich wird einmal verwendet. Daher haben "The White Stripes - The White Stripes"
und "The White Stripes - Seven Nation Army" eine Übereinstimmung von 0, weil das zweite
"The White Stripes" nicht mit dem ersten Bereich des anderen Namens verglichen werden kann, da
dieser bereits durch den ersten Bereich "verbraucht" wurde. Unsere endgültige Übereinstimmung wäre
0.

Die Scanmethode *Tags* arbeitet immer "bereichsweise". Bei der Wahl dieser Scanmethode wählen wir
auch, welche Tags verglichen werden, wobei jeder Tag ein Bereich ist.

.. _word-weighting:

Wortgewichtung
^^^^^^^^^^^^^^

Wenn diese Option aktiviert ist, ändert sie die Berechnung des Übereinstimmungsprozentsatzes
leicht, indem längere Wörter mehr zählen. Mit Wortgewichtung hat jedes Wort statt des Werts 1 bei
der Zählung der Duplikate und der Gesamtzahl der Wörter einen Wert, der der Anzahl seiner Zeichen
entspricht. Mit Wortgewichtung hätten "ab cde fghi" und "ab cde fghij" einen
Übereinstimmungsprozentsatz von 53 % (19 Zeichen insgesamt, 10 übereinstimmende Zeichen (4 für
"ab" und 6 für "cde")).

.. _similarity-matching:

Abgleich ähnlicher Wörter
^^^^^^^^^^^^^^^^^^^^^^^^^

Wenn diese Option aktiviert ist, werden ähnliche Wörter als Übereinstimmungen gezählt. Zum Beispiel
hätten "The White Stripes" und "The White Stripe" mit dieser Option eine Übereinstimmung von 100
statt 66.

Zwei Wörter gelten als ähnlich, wenn sie sich mit nur wenigen Bearbeitungsschritten (einen
Buchstaben entfernen, einen hinzufügen usw.) angleichen lassen. Das verwendete Verfahren ähnelt der
`Levenshtein-Distanz`_. Für technisch Interessierte: Die tatsächlich verwendete Funktion ist
Pythons `get_close_matches`_ mit einem Grenzwert von ``0.8``.

**Warnung:** Verwenden Sie diese Option mit Vorsicht. Wahrscheinlich erhalten Sie viele falsch
positive Ergebnisse, wenn Sie sie aktivieren. Sie hilft Ihnen aber, Duplikate zu finden, die Sie
sonst nicht gefunden hätten. Der Scanvorgang ist mit dieser Option außerdem deutlich langsamer.

.. _contents-scan:

Inhaltsbasierte Scans
---------------------

Inhaltsbasierte Scans sind viel einfacher als wortbasierte Scans. Wir lesen Dateien, und wenn der
Inhalt genau gleich ist, betrachten wir die beiden Dateien als Duplikate.

Das dauert natürlich deutlich länger als der Vergleich von Dateinamen. Um nicht unnötig ganze
Dateiinhalte zu lesen, schauen wir uns zuerst die Dateigrößen an. Nachdem wir unsere Dateien nach
Größe gruppiert haben, verwerfen wir jede Datei, die allein in ihrer Gruppe ist. Dann lesen wir
die Inhalte der verbleibenden Dateien.

Zum Vergleich der Inhalte werden xxhash-Hashes verwendet. xxhash ist kein
kryptografischer Hash und ist daher anfällig für böswillig erzeugte
Kollisionen. Ein Angreifer müsste eine gefälschte Datei mit derselben
Größe und demselben Hash wie eine Originaldatei erzeugen und Sie dazu bringen, beide zu
installieren; dann würde dupeGuru die beiden Dateien verwechseln, und Sie würden vielleicht
das Original löschen, weil Sie die Fälschung für ein Duplikat halten. Dieses
Szenario ist sehr unwahrscheinlich.

Die Einstellung :ref:`Filter Empfindlichkeit <filter-hardness>` wird bei diesem Scan ignoriert.

Ordner
^^^^^^

Dies ist ein spezieller inhaltsbasierter Scantyp. Er funktioniert wie ein normaler inhaltsbasierter
Scan, versucht aber statt doppelter Dateien doppelte Ordner zu finden.
Ein Ordner ist ein Duplikat eines anderen, wenn alle darin enthaltenen Dateien denselben
Inhalt haben wie die Dateien des anderen Ordners.

Dieser Scan ist natürlich rekursiv, und Unterordner werden geprüft. dupeGuru behält nur die
größten Fische. Wenn also zwei als übereinstimmend betrachtete Ordner Unterordner enthalten, werden
diese Unterordner nicht in die endgültigen Ergebnisse aufgenommen.

In diesem Modus erhalten wir als Ergebnisse Ordner statt Dateien.

.. _picture-blocks-scan:

Bildblöcke
----------

Der Bild-Modus von dupeGuru unterscheidet sich von seinen beiden Geschwistern. Seine Scantypen sind
völlig anders. Der erste ist sein Scan "Inhalt", was etwas zu allgemein ist, daher der Name, den
wir hier verwenden: "Bildblöcke".

Wir öffnen zuerst jedes Bild im RGB-Bitmap-Modus und zerlegen das Bild dann in "Blöcke". Wir
erstellen ein 15x15-Raster und berechnen die Durchschnittsfarbe jeder Rasterzelle. Das ist die
Phase der "Bildanalyse". Sie ist sehr zeitaufwendig, und das Ergebnis wird in einer Datenbank
zwischengespeichert (dem "Bild-Cache").

Danach können wir mit dem Vergleich beginnen. Jede Zelle im Raster (eine Durchschnittsfarbe) wird
mit der entsprechenden Zelle des anderen Bildes verglichen, und es wird eine Farbdifferenz berechnet
(das ist einfach die Summe der Differenzen von R, G und B auf beiden Seiten). All diese Summen werden
zu einer endgültigen "Punktzahl" addiert.

Wenn diese Punktzahl kleiner als oder gleich ``100 - Schwellenwert`` ist, haben wir eine
Übereinstimmung.

Ein Schwellenwert von 100 fügt die zusätzliche Bedingung hinzu, dass die Bilder genau gleich sein
müssen (durch die Mittelwertbildung kann der Zellenvergleich ``0`` ergeben, auch wenn Bilder nicht
genau gleich sind, aber da "100 %" "genau gleich" nahelegt, verwerfen wir solche Fälle). Wenn Sie
Bilder finden möchten, die sehr, sehr ähnlich sind, aber trotzdem kleine unscharfe Unterschiede
zulassen, wählen Sie 99 %.

Dieser zweite Teil des Scans ist rechenintensiv und kann recht lange dauern. Diese Aufgabe wurde so
gestaltet, dass sie Mehrkern-CPUs nutzt, und nach bestem Können optimiert, aber Tatsache ist, dass
wir wegen der Unschärfe der Aufgabe trotzdem jedes Bild mit jedem anderen vergleichen müssen, was
den Algorithmus quadratisch macht (wenn ``N`` die Anzahl der zu vergleichenden Bilder ist, beträgt
die Anzahl der durchzuführenden Vergleiche ``N*N``).

Dieser Algorithmus ist sehr naiv, funktioniert in der Praxis aber recht gut. Wenn Sie einen
besseren Algorithmus beherrschen und dupeGuru verbessern möchten, lassen Sie es mich unbedingt
wissen!

EXIF Zeitstempel
----------------

Dieser ist einfach. Wir lesen die EXIF-Informationen jedes Bildes und extrahieren den Tag
``DateTimeOriginal``. Wenn der Tag bei zwei Bildern gleich ist, gelten sie als Duplikate.

**Warnung:** Bearbeitete Bilder behalten oft denselben EXIF-Zeitstempel. Achten Sie also auf falsch
positive Ergebnisse, wenn Sie diesen Scantyp verwenden.

.. _Levenshtein-Distanz: http://en.wikipedia.org/wiki/Levenshtein_distance
.. _get_close_matches: http://docs.python.org/3/library/difflib.html#difflib.get_close_matches
