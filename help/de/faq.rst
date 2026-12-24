Häufig gestellte Fragen
=======================

.. contents::

Was ist dupeGuru?
-----------------

dupeGuru ist ein Werkzeug, um doppelte Dateien auf Ihrem Computer zu finden. Es hat drei Betriebsmodi:
Standard, Musik und Bild. Jeder Modus hat seine eigenen speziellen Einstellungen.

Jeder Modus hat mehrere Scantypen, etwa Dateiname, Inhalt oder Tags. Einige Scantypen bieten
einen fortschrittlichen unscharfen Vergleichsalgorithmus, mit dem Sie Duplikate finden können, die andere, starrere
Duplikatscanner nicht finden.

Was macht es besonders?
-----------------------

Vor allem die Anpassbarkeit. Es gibt viele Scanoptionen, mit denen Sie genau die
Art von Ergebnissen erhalten, die Sie wirklich suchen.

Wie sicher ist die Verwendung von dupeGuru?
-------------------------------------------

Sehr sicher. dupeGuru wurde so entwickelt, dass Sie keine Dateien löschen, die Sie nicht löschen wollten.
Erstens gibt es das System der Referenzordner, mit dem Sie Ordner festlegen, aus denen dupeGuru Sie
auf **keinen** Fall Dateien löschen lassen soll, und zweitens gibt es das System der Gruppenreferenz,
das dafür sorgt, dass Sie **immer** mindestens ein Mitglied der Duplikatgruppe behalten.

Wie kann ich einen Fehler melden oder eine Funktion vorschlagen?
----------------------------------------------------------------

dupeGuru wird auf `GitHub`_ gehostet, und dort werden auch die Issues verwaltet. Am besten melden Sie einen
Fehler oder schlagen eine Funktion vor, indem Sie sich bei GitHub registrieren und `ein Issue eröffnen`_.

Das Markierungsfeld einer Datei, die ich löschen möchte, ist deaktiviert. Was muss ich tun?
-------------------------------------------------------------------------------------------

Sie können die Referenz (die erste Datei) einer Duplikatgruppe nicht markieren. Sie können aber
eine Duplikatdatei zur Referenz befördern. Wenn also eine Datei, die Sie markieren möchten, die Referenz ist, wählen Sie eine
Duplikatdatei der Gruppe aus, die Sie zur Referenz befördern möchten, und klicken Sie auf
**Aktionen-->Mache Auswahl zur Referenz**. Stammt die Referenzdatei aus einem Referenzordner
(Dateiname in blauer Schrift), können Sie sie nicht von der Referenzposition entfernen.

Ich habe einen Ordner, aus dem ich auf keinen Fall Dateien löschen möchte.
--------------------------------------------------------------------------

Wenn Sie sicher sein wollen, dass dupeGuru niemals eine Datei aus einem bestimmten Ordner löscht, setzen Sie
seinen Zustand unter :doc:`folders` auf **Referenz**.

Was bedeutet der Hinweis „(X verworfen)“ in der Statusleiste?
-------------------------------------------------------------

In manchen Fällen werden aus Sicherheitsgründen einige Übereinstimmungen nicht in die endgültigen Ergebnisse aufgenommen. Ein
Beispiel: Wir haben 3 Dateien: A, B und C. Wir scannen sie mit einer niedrigen Filterempfindlichkeit. Der Scanner
stellt fest, dass A zu B passt und A zu C passt, B aber **nicht** zu C. Hier hat dupeGuru
ein gewisses Problem. Es kann keine Duplikatgruppe mit A, B und C bilden, weil nicht alle
Dateien der Gruppe zueinander passen würden. Es könnte 2 Gruppen bilden: eine Gruppe A-B und eine Gruppe A-C,
tut das aber aus Sicherheitsgründen nicht. Denken wir darüber nach: Wenn B nicht zu C passt, bedeutet das
wahrscheinlich, dass B, C oder beide gar keine Duplikate sind. Gäbe es 2 Gruppen (A-B
und A-C), würden Sie am Ende sowohl B als auch C löschen. Und wenn eine davon kein Duplikat ist, ist das
wirklich nicht das, was Sie wollen, oder? Daher verwirft dupeGuru in einem solchen Fall die
Übereinstimmung A-C (und zeigt einen Hinweis in der Statusleiste an). Wenn Sie also B löschen und erneut scannen, erhalten Sie
in Ihren nächsten Ergebnissen eine Übereinstimmung A-C.

Bei wortbasierten Scans zählt er auch die Referenzdateien, die weggelassen wurden, weil sie mit der
Referenz der Gruppe identisch sind.

Ich möchte alle Dateien aus einem bestimmten Ordner markieren. Was kann ich tun?
--------------------------------------------------------------------------------

Aktivieren Sie den Modus :doc:`Nur Duplikate anzeigen <results>` und klicken Sie auf die Spalte Ordner, um Ihre Duplikate
nach Ordner zu sortieren. Dann können Sie leicht alle Duplikate aus demselben Ordner auswählen und anschließend
die Leertaste drücken, um alle ausgewählten Duplikate zu markieren.

Ich möchte alle Dateien entfernen, die mehr als 300 KB von ihrer Referenzdatei abweichen. Was kann ich tun?
-----------------------------------------------------------------------------------------------------------

* Aktivieren Sie den Modus :doc:`Nur Duplikate anzeigen <results>`.
* Aktivieren Sie den Modus **Zeige Delta-Werte**.
* Klicken Sie auf die Spalte „Größe“, um die Ergebnisse nach Größe zu sortieren.
* Wählen Sie alle Duplikate unter -300 aus.
* Klicken Sie auf **Entferne Auswahl aus den Ergebnissen**.
* Wählen Sie alle Duplikate über 300 aus.
* Klicken Sie auf **Entferne Auswahl aus den Ergebnissen**.

Ich möchte meine zuletzt geänderten Dateien zu Referenzdateien machen. Was kann ich tun?
----------------------------------------------------------------------------------------

* Aktivieren Sie den Modus :doc:`Nur Duplikate anzeigen <results>`.
* Aktivieren Sie den Modus **Zeige Delta-Werte**.
* Klicken Sie auf die Spalte „Geändert“, um die Ergebnisse nach Änderungsdatum zu sortieren.
* Klicken Sie erneut auf die Spalte „Geändert“, um die Sortierreihenfolge umzukehren.
* Wählen Sie alle Duplikate über 0 aus.
* Klicken Sie auf **Mache Auswahl zur Referenz**.

Ich möchte alle Duplikate markieren, die das Wort „copy“ enthalten. Wie mache ich das?
--------------------------------------------------------------------------------------

* Geben Sie „copy“ in das Suchfeld „Filter“ oben rechts im Ergebnisfenster ein.
* Klicken Sie auf **Markieren-->Alles markieren**.

Ich möchte alle Lieder entfernen, die mehr als 3 Sekunden von ihrer Referenzdatei abweichen. Was kann ich tun?
--------------------------------------------------------------------------------------------------------------

* Aktivieren Sie den Modus :doc:`Nur Duplikate anzeigen <results>`.
* Aktivieren Sie den Modus **Zeige Delta-Werte**.
* Klicken Sie auf die Spalte „Zeit“, um die Ergebnisse nach Zeit zu sortieren.
* Wählen Sie alle Duplikate unter -00:03 aus.
* Klicken Sie auf **Entferne Auswahl aus den Ergebnissen**.
* Wählen Sie alle Duplikate über 00:03 aus.
* Klicken Sie auf **Entferne Auswahl aus den Ergebnissen**.

Ich möchte meine Lieder mit der höchsten Bitrate zu Referenzdateien machen. Was kann ich tun?
---------------------------------------------------------------------------------------------

* Aktivieren Sie den Modus :doc:`Nur Duplikate anzeigen <results>`.
* Aktivieren Sie den Modus **Zeige Delta-Werte**.
* Klicken Sie auf die Spalte „Bitrate“, um die Ergebnisse nach Bitrate zu sortieren.
* Klicken Sie erneut auf die Spalte „Bitrate“, um die Sortierreihenfolge umzukehren.
* Wählen Sie alle Duplikate über 0 aus.
* Klicken Sie auf **Mache Auswahl zur Referenz**.

Ich möchte nicht, dass [live]- und [remix]-Versionen meiner Lieder als Duplikate gezählt werden. Wie mache ich das?
-------------------------------------------------------------------------------------------------------------------

Wenn Ihr Vergleichsschwellenwert niedrig genug ist, landen wahrscheinlich Live- und Remix-Versionen
Ihrer Lieder in Ihren Ergebnissen. Das lässt sich nicht verhindern, aber Sie können
sie nach dem Scan leicht aus Ihren Ergebnissen entfernen: mit dem Filtern nach dem
Scan. Wenn Sie zum Beispiel jedes Lied mit irgendetwas in eckigen Klammern
[] entfernen möchten:

* Geben Sie „[*]“ in das Feld „Filter“ oben rechts im Ergebnisfenster ein.
* Klicken Sie auf **Markieren-->Alles markieren**.
* Klicken Sie auf **Aktionen-->Entferne Auswahl aus den Ergebnissen**.

Der Schieberegler „Filter Empfindlichkeit“ in den Einstellungen lässt sich nicht bewegen!
-----------------------------------------------------------------------------------------

Dieser Schieberegler ist nur für Scantypen relevant, die „Unschärfe“ unterstützen. Viele Scantypen, etwa
der Typ „Inhalt“, unterstützen nur exakte Übereinstimmungen. Ist einer dieser Typen ausgewählt, ist der Schieberegler deaktiviert.

Auf manchen Betriebssystemen ist schwerer zu erkennen als auf anderen, dass er deaktiviert ist, aber wenn Sie den
Schieberegler nicht bewegen können, ist diese Einstellung für Ihren aktuellen Scantyp irrelevant.

Ich habe versucht, meine Duplikate in den Papierkorb zu schicken, aber dupeGuru sagt mir, dass das nicht geht. Warum? Was kann ich tun?
---------------------------------------------------------------------------------------------------------------------------------------

Meistens liegt der Grund, warum dupeGuru Dateien nicht in den Papierkorb schicken kann, an den Dateiberechtigungen.
Sie benötigen *Schreibrechte* für die Dateien, die Sie in den Papierkorb schicken möchten.

Wenn dupeGuru Ihnen nach dem Korrigieren der Berechtigungen immer noch Probleme macht, aktivieren Sie die Option „Ohne Papierkorb
löschen“, die Ihnen angeboten wird, wenn Sie **Verschiebe Markierte in den Papierkorb...** auslösen. Dann werden die Dateien nicht
in den Papierkorb geschickt, sondern sofort gelöscht. In manchen Fällen, zum Beispiel auf einem Netzwerkspeicher
(NAS), hat das funktioniert, wenn das normale Löschen nicht klappte.

Warum ist der Inhalts-Scan im Modus Bild so langsam?
----------------------------------------------------

Diese Scanmethode unterscheidet sich stark von den anderen Methoden. Sie kann doppelte Fotos erkennen, auch wenn sie
nicht exakt gleich sind. Diese sehr praktische Fähigkeit hat ihren Preis: Zeit. Jedes Bild muss
einzeln und unscharf mit allen anderen (zumindest allen anderen derselben Menge möglicher Treffer) verglichen
werden, und das kostet viel Rechenleistung.

Wenn Sie nur exakte Duplikate finden müssen, verwenden Sie einfach den Standardmodus von dupeGuru mit der
Scanmethode Inhalt. Wenn Ihre Fotos EXIF-Tags haben, können Sie auch die Scanmethode „EXIF“ ausprobieren, die
viel schneller ist.

Wo befinden sich die Benutzerdateien?
-------------------------------------

Aus irgendeinem Grund möchten Sie die Benutzerdateien von dupeGuru (Debug-Protokolle, Caches usw.) entfernen oder bearbeiten.
Wo sie sich befinden, hängt von Ihrer Plattform ab:

* Linux: ``~/.local/share/Hardcoded Software/dupeGuru``
* Mac OS X: ``~/Library/Application Support/Hardcoded Software/dupeGuru``
* Windows: ``%APPDATA%\Hardcoded Software\dupeGuru``
* Windows, portable Kopie (der ``.zip``-Download): der Ordner ``data`` neben dem Programm

Die Einstellungen werden an anderer Stelle gespeichert:

* Linux: ``~/.config/Hardcoded Software/dupeGuru.conf``
* Mac OS X: Im integrierten ``defaults``-System, als ``com.hardcoded-software.dupeGuru``
* Windows: ``%APPDATA%\Hardcoded Software\dupeGuru\settings.ini``
* Windows, portable Kopie: die Datei ``settings.ini`` neben dem Programm

.. _GitHub: https://github.com/carlbyington2/dupeguru
.. _ein Issue eröffnen: https://github.com/carlbyington2/dupeguru/issues
