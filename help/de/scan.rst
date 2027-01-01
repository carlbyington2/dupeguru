Der Scanvorgang
===============

.. contents::

dupeGuru kennt 3 grundlegende Arten zu scannen: :ref:`worded-scan`, :ref:`contents-scan` und
:ref:`Bildblöcke <picture-blocks-scan>`. Die ersten beiden Arten sind für die Modi Standard und Musik,
die letzte für den Modus Bild. Der Scanvorgang wird über den
:doc:`Einstellungsbereich <preferences>` konfiguriert.

.. _worded-scan:

Wortbasierte Scans
------------------

Wortbasierte Scans entnehmen jeder Datei eine Zeichenkette und zerlegen sie in Wörter. Die Zeichenkette kann aus zwei
verschiedenen Quellen stammen: **Dateiname** oder **Tags** (nur im Modus Musik).

Wenn unsere Quelle Musik-Tags sind, müssen wir wählen, welche Tags verwendet werden. Wenn wir zum Beispiel die Tags
*Künstler* und *Titel* analysieren, erhalten wir Zeichenketten wie
„The White Stripes - Seven Nation Army“.

Wörter werden an Leerzeichen getrennt, wobei alle Satzzeichen entfernt werden (manche werden durch Leerzeichen ersetzt, manche
durch nichts) und alle Wörter in Kleinbuchstaben umgewandelt werden. Die Zeichenkette „This guy's song(remix)“ ergibt zum Beispiel
*this*, *guys*, *song* und *remix*.

Damit Scans schnell bleiben, wird ein Wort, das in 50 oder mehr Dateien vorkommt, nicht verwendet,
um zu finden, welche Dateien verglichen werden, es sei denn, alle Wörter einer Datei sind so häufig.
Deshalb wird „untitled document copy“ nicht mit Tausenden von „untitled document“-Dateien
verglichen. Verglichene Dateien zählen weiterhin alle ihre Wörter im unten beschriebenen
Übereinstimmungsgrad.

Danach beginnt der eigentliche Scan. Duplikate zu finden heißt nur herauszufinden, wie
viele Wörter zwei gegebene Zeichenketten gemeinsam haben. Beträgt die :ref:`Filterempfindlichkeit <filter-hardness>`
zum Beispiel ``80``, müssen 80 % der Wörter zweier Zeichenketten übereinstimmen. Um den
Übereinstimmungsgrad zu bestimmen, zählt dupeGuru zuerst die Gesamtzahl der Wörter in **beiden** Zeichenketten, dann
die Zahl der übereinstimmenden Wörter (jedes übereinstimmende Wort zählt doppelt) und teilt dann die Zahl der übereinstimmenden
Wörter durch die Gesamtzahl der Wörter. Ist das Ergebnis größer oder gleich der Filterempfindlichkeit,
haben wir ein Duplikat. Zum Beispiel haben „a b c d“ und „c d e“ einen Übereinstimmungsgrad von 57
(4 übereinstimmende Wörter, 7 Wörter insgesamt).

Bereiche
^^^^^^^^

Dateinamen von Liedern bestehen oft aus mehreren unterschiedlichen Teilen, und das kann Probleme verursachen. Nehmen wir zum Beispiel
diese beiden Lieder: „Dolly Parton - I Will Always Love You“ und
„Whitney Houston - I Will Always Love You“. Es ist eindeutig nicht dasselbe Lied (sie stammen von
verschiedenen Künstlern), aber sie haben trotzdem eine Übereinstimmung von 71 %! Das bedeutet, dass wir mit einer naiven
Scanmethode diese Lieder als falsches Duplikat erhalten würden, sobald wir bei unserer Duplikatsuche etwas tiefer graben
und den Schwellenwert etwas senken.

Deshalb gibt es das Konzept der „Bereiche“. Bereiche werden durch Bindestriche (``-``) getrennt. Wenn der
Scantyp „Dateiname - Bereiche“ gewählt ist, wird jeder Bereich einzeln verglichen. Unser endgültiger Übereinstimmungswert
ist dann der niedrigste aller Bereiche. In unserem Beispiel stimmt der Titel zu 100 % überein, der
Künstler aber zu 0 %, sodass unser endgültiger Übereinstimmungswert 0 ist.

Manchmal sind unsere Dateinamen von Liedern nicht ganz einheitlich, sodass wir am Ende
„The White Stripes - Seven Nation Army“ und „Seven Nation Army - The White Stripes“ haben können. Deshalb
gibt es den Scantyp „Dateiname - Bereiche (ohne Reihenfolge)“. Bei diesem Scantyp werden alle Bereiche
miteinander verglichen, und der höchste Wert wird behalten. Der endgültige Übereinstimmungswert ist dann der niedrigste von
allen. In unserem Fall ist der endgültige Übereinstimmungswert 100.

Hinweis: Jeder Bereich wird nur einmal verwendet. Daher haben „The White Stripes - The White Stripes“ und
„The White Stripes - Seven Nation Army“ einen Übereinstimmungswert von 0, weil das zweite
„The White Stripes“ nicht mit dem ersten Bereich des anderen Namens verglichen werden kann, da dieser bereits
vom ersten Bereich „verbraucht“ wurde. Unser endgültiger Übereinstimmungswert wäre 0.

Die Scanmethode *Tags* arbeitet immer mit „Bereichen“. Bei der Wahl dieser Scanmethode wählen wir auch aus, welche
Tags verglichen werden, wobei jeder Tag ein Bereich ist.

.. _word-weighting:

Wortgewichtung
^^^^^^^^^^^^^^

Wenn diese Option aktiviert ist, ändert sie die Berechnung des Übereinstimmungsgrads leicht, indem längere
Wörter mehr zählen. Bei der Wortgewichtung hat jedes Wort statt des Werts 1 in der Zahl der Übereinstimmungen und der
Gesamtzahl der Wörter einen Wert, der der Anzahl seiner Zeichen entspricht. Mit
Wortgewichtung hätten „ab cde fghi“ und „ab cde fghij“ einen Übereinstimmungsgrad von 53 % (19 Zeichen
insgesamt, 10 übereinstimmende Zeichen (4 für „ab“ und 6 für „cde“)).

.. _similarity-matching:

Ähnlichkeitsabgleich
^^^^^^^^^^^^^^^^^^^^

Wenn diese Option aktiviert ist, werden ähnliche Wörter als Übereinstimmungen gezählt. Zum Beispiel hätten „The White Stripes“ und
„The White Stripe“ mit dieser Option einen Übereinstimmungswert von 100 statt 66.

Zwei Wörter gelten als ähnlich, wenn sie sich mit nur wenigen Bearbeitungsschritten angleichen lassen (einen
Buchstaben entfernen, einen hinzufügen usw.). Das verwendete Verfahren ähnelt der
`Levenshtein-Distanz`_. Für technisch Interessierte: Die tatsächlich verwendete Funktion ist
Pythons `get_close_matches`_ mit einem Grenzwert von ``0.8``.

**Warnung:** Verwenden Sie diese Option mit Vorsicht. Wahrscheinlich erhalten Sie damit viele falsche Treffer
in Ihren Ergebnissen. Sie hilft Ihnen jedoch, Duplikate zu finden, die Sie sonst nicht
gefunden hätten. Der Scanvorgang ist mit dieser Option außerdem deutlich langsamer.

.. _contents-scan:

Inhaltsbasierte Scans
---------------------

Inhaltsbasierte Scans sind viel einfacher als wortbasierte. Wir lesen die Dateien, und wenn der Inhalt genau
gleich ist, betrachten wir die beiden Dateien als Duplikate.

Das dauert natürlich deutlich länger als der Vergleich von Dateinamen, und um nicht unnötig ganze
Dateiinhalte zu lesen, betrachten wir zuerst die Dateigrößen. Nachdem wir die Dateien nach Größe gruppiert haben, verwerfen wir
jede Datei, die allein in ihrer Gruppe ist. Dann lesen wir den Inhalt der verbleibenden Dateien.

Zum Vergleich der Inhalte werden xxhash-Hashes verwendet. xxhash ist kein
kryptografischer Hash und daher anfällig für böswillig herbeigeführte
Kollisionen. Ein Angreifer müsste eine gefälschte Datei mit derselben
Größe und demselben Hash wie eine Originaldatei erzeugen, Sie dazu bringen, beide zu installieren,
und dann würde dupeGuru die beiden Dateien verwechseln, und Sie würden vielleicht
das Original löschen, weil Sie die Fälschung für ein Duplikat halten. Dieses
Szenario ist sehr unwahrscheinlich.

Die Hashes werden in einem Hash-Cache gespeichert und wiederverwendet, solange sich Größe und
Änderungszeit einer Datei nicht ändern, sodass nur der erste Scan eines Ordners seine Dateien
vollständig liest. **Datei-->Zwischenspeicher leeren** leert ihn, zusammen mit dem Bild-Cache.

Leere Dateien passen alle zueinander, ohne gelesen zu werden, wenn **Ignoriere Dateien kleiner als**
ausgeschaltet ist (standardmäßig ist es eingeschaltet).

Dateien, die nicht gelesen werden können, passen nie zu anderen und werden im Debug-Protokoll
aufgeführt.

Die Einstellung :ref:`Filterempfindlichkeit <filter-hardness>` wird bei diesem Scan ignoriert.

.. _folders-scan:

Ordner
^^^^^^

Dies ist ein spezieller Inhalts-Scantyp. Er funktioniert wie ein normaler Inhalts-Scan, versucht aber
statt doppelter Dateien doppelte Ordner zu finden.
Ein Ordner ist ein Duplikat eines anderen, wenn alle Dateien, die er enthält, denselben
Inhalt wie die Dateien des anderen Ordners haben. Auch Links in den Ordnern, etwa symbolische
Links, müssen dieselben Namen haben und zu denselben Zielen führen.

Dieser Scan ist natürlich rekursiv, und Unterordner werden geprüft. dupeGuru behält nur die größten
Fische. Wenn also zwei als übereinstimmend geltende Ordner Unterordner enthalten, werden diese
Unterordner nicht in die endgültigen Ergebnisse aufgenommen.

Wenn Sie sowohl einen Ordner als auch einen Link auf ihn zur Ordnerliste hinzufügen, wird der Ordner nur
einmal aufgeführt. Er ist also nie ein Duplikat von sich selbst. Mehr über Links finden Sie unter :doc:`folders`.

In diesem Modus erhalten wir als Ergebnisse Ordner statt Dateien.

.. _picture-blocks-scan:

Bildblöcke
----------

Der Modus Bild von dupeGuru unterscheidet sich von seinen beiden Freunden. Seine Scantypen sind völlig anders.
Der erste ist sein „Inhalt“-Scan, was etwas zu allgemein ist, daher der Name, den wir hier verwenden:
„Bildblöcke“.

Wir öffnen zunächst jedes Bild im RGB-Bitmap-Modus und „zerlegen“ das Bild dann „in Blöcke“. Wir erstellen ein
15x15-Raster und berechnen die Durchschnittsfarbe jeder Rasterkachel. Das ist die Phase der „Bildanalyse“.
Sie ist sehr zeitaufwendig, und das Ergebnis wird in einer Datenbank zwischengespeichert (dem „Bild-Cache“).

Danach können wir mit dem Vergleichen beginnen. Jede Kachel im Raster (eine Durchschnittsfarbe) wird
mit der entsprechenden Kachel des anderen Bildes verglichen, und es wird eine Farbdifferenz berechnet (das ist einfach
die Summe der Differenzen von R, G und B auf jeder Seite). Alle diese Summen werden zu einem endgültigen „Wert“ addiert.

Ist dieser Wert kleiner oder gleich ``100 - threshold``, haben wir eine Übereinstimmung.

Ein Schwellenwert von 100 fügt die zusätzliche Bedingung hinzu, dass die Bilder exakt gleich sein müssen (es ist
möglich, dass der Kachelvergleich durch die Mittelwertbildung ``0`` für Bilder ergibt, die nicht exakt
gleich sind, aber da „100 %“ „exakt gleich“ nahelegt, verwerfen wir solche Fälle). Wenn Sie
sehr, sehr ähnliche Bilder finden, aber trotzdem ein paar unscharfe Unterschiede zulassen möchten, wählen Sie 99 %.

Dieser zweite Teil des Scans ist rechenintensiv und kann recht lange dauern. Diese Aufgabe wurde
so gestaltet, dass sie Mehrkern-CPUs nutzt, und nach bestem Können optimiert, aber
Tatsache ist, dass wir wegen der Unschärfe der Aufgabe trotzdem jedes Bild
mit jedem anderen vergleichen müssen, was den Algorithmus quadratisch macht (wenn ``N`` die Anzahl der zu vergleichenden Bilder ist, ist die
Anzahl der durchzuführenden Vergleiche ``N*N``).

Verglichen werden allerdings nur Bilder, die übereinstimmen können. Die Bilder werden nach ihren
Abmessungen in Mengen aufgeteilt, außer wenn „Gleiche Bilder mit unterschiedlicher Auflösung ab“
eingeschaltet ist; bei eingeschaltetem „Gleiche Bilder mit unterschiedlicher Drehung ab“ liegen ein
Bild und seine Drehung in derselben Menge. Innerhalb einer Menge werden zwei Bilder, deren
Gesamtfarben zu weit auseinanderliegen, um den Schwellenwert zu erreichen, nie verglichen. Das macht
Scans großer Sammlungen viel schneller.

dupeGuru liest Bilder in den Formaten JPEG, PNG, GIF, BMP, TIFF und WebP. Es liest auch HEIC, HEIF,
AVIF, JPEG XL, JPEG 2000, Photoshop (``.psd``) und Kamera-Rohdaten (RAW, etwa ``.cr2``, ``.cr3``,
``.nef``, ``.arw`` und ``.dng``), wenn die Qt-Plugins dafür installiert sind. Unter Linux sind sie
im Paket der KDE-Bildformate enthalten: ``kf6-kimageformats`` unter Fedora,
``kimageformat6-plugins`` unter Debian und Ubuntu und ``kimageformats`` unter Arch Linux. Fehlt das
Plugin für ein Format, werden Bilder dieses Formats beim Scan ausgelassen.

Ein RAW-Bild und das zugleich aufgenommene JPEG-Bild können übereinstimmen oder auch nicht, da die
Kamera ihre JPEG-Bilder auf eigene Weise verarbeitet. Um beide zu behalten, schalten Sie „Dateitypen
dürfen gemischt werden“ aus.

EXIF Zeitstempel
----------------

Dieser ist einfach. Wir lesen die EXIF-Informationen jedes Bildes und entnehmen den Tag ``DateTimeOriginal``.
Ist dieser Tag bei zwei Bildern gleich, gelten sie als Duplikate.

**Warnung:** Bearbeitete Bilder behalten oft denselben EXIF-Zeitstempel, achten Sie also auf falsche Treffer,
wenn Sie diesen Scantyp verwenden.

Der Zeitstempel zählt nur ganze Sekunden, daher passen Serienaufnahmen aus derselben Sekunde
zueinander.

Eine Kamera, deren Uhr nie gestellt wurde, gibt all ihren Fotos dasselbe Standarddatum.

Bilder, deren Zeitstempel nur aus Nullen besteht (0000:00:00 00:00:00), passen nie.

Bilder müssen außerdem dieselben Abmessungen haben, außer wenn „Gleiche Bilder mit unterschiedlicher
Auflösung ab“ eingeschaltet ist.

.. _Levenshtein-Distanz: http://en.wikipedia.org/wiki/Levenshtein_distance
.. _get_close_matches: http://docs.python.org/3/library/difflib.html#difflib.get_close_matches
