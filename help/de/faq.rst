Häufig gestellte Fragen
=======================

.. contents::

Was ist dupeGuru?
-----------------

dupeGuru ist ein Werkzeug, um doppelte Dateien auf Ihrem Computer zu finden. Es hat drei
Betriebsmodi: Standard, Musik und Bild. Jeder Modus hat seine eigenen spezialisierten Einstellungen.

Jeder Modus hat mehrere Scantypen, etwa Dateiname, Inhalt und Tags. Einige Scantypen bieten einen
fortschrittlichen unscharfen Vergleichsalgorithmus, mit dem Sie Duplikate finden, die andere,
starrere Duplikat-Scanner nicht finden.

Was macht es besonders?
-----------------------

Vor allem die Anpassbarkeit. Es gibt viele Scanoptionen, mit denen Sie genau die Art von
Ergebnissen erhalten, nach denen Sie wirklich suchen.

Wie sicher ist die Verwendung von dupeGuru?
-------------------------------------------

Sehr sicher. dupeGuru wurde so entwickelt, dass Sie keine Dateien löschen, die Sie nicht löschen
wollten. Erstens gibt es das System der Referenzordner, mit dem Sie Ordner festlegen können, aus denen
dupeGuru Sie auf **keinen** Fall Dateien löschen lassen soll, und zweitens gibt es das System der
Gruppenreferenz, das sicherstellt, dass Sie **immer** mindestens ein Mitglied der Duplikatgruppe
behalten.

Wie kann ich einen Fehler melden oder eine Funktion vorschlagen?
----------------------------------------------------------------

dupeGuru wird auf `GitHub`_ gehostet, wo auch die Issues verwaltet werden. Der beste Weg, einen
Fehler zu melden oder eine Funktion vorzuschlagen, ist, sich bei GitHub anzumelden und
`ein Issue zu eröffnen`_.

Das Markierungsfeld einer Datei, die ich löschen möchte, ist deaktiviert. Was muss ich tun?
-------------------------------------------------------------------------------------------

Sie können die Referenz (die erste Datei) einer Duplikatgruppe nicht markieren. Sie können aber eine
Duplikatdatei zur Referenz machen. Wenn also eine Datei, die Sie markieren möchten, die Referenz ist,
wählen Sie in der Gruppe eine Duplikatdatei aus, die Sie zur Referenz machen möchten, und klicken
Sie auf **Aktionen-->Mache Auswahl zur Referenz**. Wenn die Referenzdatei aus einem Referenzordner
stammt (Dateiname in blauer Schrift), können Sie sie nicht von der Referenzposition entfernen.

Ich habe einen Ordner, aus dem ich auf keinen Fall Dateien löschen möchte.
--------------------------------------------------------------------------

Wenn Sie sicher sein wollen, dass dupeGuru niemals Dateien aus einem bestimmten Ordner löscht,
setzen Sie seinen Zustand unter :doc:`folders` auf **Referenz**.

Was bedeutet der Hinweis '(X verworfen)' in der Statusleiste?
-------------------------------------------------------------

In manchen Fällen werden einige Übereinstimmungen aus Sicherheitsgründen nicht in die endgültigen
Ergebnisse aufgenommen. Ein Beispiel: Wir haben 3 Dateien: A, B und C. Wir scannen sie mit einer
niedrigen Filter Empfindlichkeit. Der Scanner stellt fest, dass A mit B übereinstimmt und A mit C,
aber B **nicht** mit C. Hier hat dupeGuru ein gewisses Problem. Es kann keine Duplikatgruppe mit A, B
und C erstellen, weil nicht alle Dateien der Gruppe miteinander übereinstimmen würden. Es könnte
2 Gruppen erstellen: eine Gruppe A-B und eine Gruppe A-C, tut es aber aus Sicherheitsgründen nicht.
Denken wir darüber nach: Wenn B nicht mit C übereinstimmt, bedeutet das wahrscheinlich, dass B, C oder
beide in Wirklichkeit keine Duplikate sind. Gäbe es 2 Gruppen (A-B und A-C), würden Sie am Ende
sowohl B als auch C löschen. Und wenn eine davon kein Duplikat ist, wollen Sie das wirklich nicht,
oder? Was dupeGuru in einem solchen Fall also tut, ist, die Übereinstimmung A-C zu verwerfen (und
einen Hinweis in der Statusleiste anzuzeigen). Wenn Sie also B löschen und erneut scannen, erhalten
Sie in Ihren nächsten Ergebnissen eine Übereinstimmung A-C.

Ich möchte alle Dateien aus einem bestimmten Ordner markieren. Was kann ich tun?
--------------------------------------------------------------------------------

Aktivieren Sie den Modus :doc:`Nur Duplikate anzeigen <results>` und klicken Sie auf die Spalte
Ordner, um Ihre Duplikate nach Ordner zu sortieren. Dann können Sie ganz einfach alle Duplikate aus
demselben Ordner auswählen und die Leertaste drücken, um alle ausgewählten Duplikate zu markieren.

Ich möchte alle Dateien entfernen, die mehr als 300 KB von ihrer Referenzdatei abweichen. Was kann ich tun?
-----------------------------------------------------------------------------------------------------------

* Aktivieren Sie den Modus :doc:`Nur Duplikate anzeigen <results>`.
* Aktivieren Sie den Modus **Zeige Delta-Werte**.
* Klicken Sie auf die Spalte "Größe", um die Ergebnisse nach Größe zu sortieren.
* Wählen Sie alle Duplikate unter -300 aus.
* Klicken Sie auf **Entferne Auswahl aus den Ergebnissen**.
* Wählen Sie alle Duplikate über 300 aus.
* Klicken Sie auf **Entferne Auswahl aus den Ergebnissen**.

Ich möchte meine zuletzt geänderten Dateien zu Referenzdateien machen. Was kann ich tun?
----------------------------------------------------------------------------------------

* Aktivieren Sie den Modus :doc:`Nur Duplikate anzeigen <results>`.
* Aktivieren Sie den Modus **Zeige Delta-Werte**.
* Klicken Sie auf die Spalte "Geändert", um die Ergebnisse nach Änderungsdatum zu sortieren.
* Klicken Sie erneut auf die Spalte "Geändert", um die Sortierreihenfolge umzukehren.
* Wählen Sie alle Duplikate über 0 aus.
* Klicken Sie auf **Mache Auswahl zur Referenz**.

Ich möchte alle Duplikate markieren, die das Wort "copy" enthalten. Wie mache ich das?
--------------------------------------------------------------------------------------

* Geben Sie "copy" in das Feld "Filter" in der oberen rechten Ecke des Ergebnisfensters ein.
* Klicken Sie auf **Markieren --> Alles markieren**.

Ich möchte alle Lieder entfernen, die mehr als 3 Sekunden von ihrer Referenzdatei abweichen. Was kann ich tun?
--------------------------------------------------------------------------------------------------------------

* Aktivieren Sie den Modus :doc:`Nur Duplikate anzeigen <results>`.
* Aktivieren Sie den Modus **Zeige Delta-Werte**.
* Klicken Sie auf die Spalte "Zeit", um die Ergebnisse nach Zeit zu sortieren.
* Wählen Sie alle Duplikate unter -00:03 aus.
* Klicken Sie auf **Entferne Auswahl aus den Ergebnissen**.
* Wählen Sie alle Duplikate über 00:03 aus.
* Klicken Sie auf **Entferne Auswahl aus den Ergebnissen**.

Ich möchte meine Lieder mit der höchsten Bitrate zu Referenzdateien machen. Was kann ich tun?
---------------------------------------------------------------------------------------------

* Aktivieren Sie den Modus :doc:`Nur Duplikate anzeigen <results>`.
* Aktivieren Sie den Modus **Zeige Delta-Werte**.
* Klicken Sie auf die Spalte "Bitrate", um die Ergebnisse nach Bitrate zu sortieren.
* Klicken Sie erneut auf die Spalte "Bitrate", um die Sortierreihenfolge umzukehren.
* Wählen Sie alle Duplikate über 0 aus.
* Klicken Sie auf **Mache Auswahl zur Referenz**.

Ich möchte nicht, dass [live]- und [remix]-Versionen meiner Lieder als Duplikate gezählt werden. Wie mache ich das?
-------------------------------------------------------------------------------------------------------------------

Wenn Ihr Vergleichsschwellenwert niedrig genug ist, landen wahrscheinlich Live- und Remix-Versionen
Ihrer Lieder in Ihren Ergebnissen. Das lässt sich nicht verhindern, aber Sie können etwas tun, um
sie nach dem Scan leicht aus Ihren Ergebnissen zu entfernen: Filtern nach dem Scan. Wenn Sie zum
Beispiel alle Lieder entfernen möchten, die irgendetwas in eckigen Klammern [] enthalten:

* Geben Sie "[*]" in das Feld "Filter" in der oberen rechten Ecke des Ergebnisfensters ein.
* Klicken Sie auf **Markieren --> Alles markieren**.
* Klicken Sie auf **Aktionen --> Entferne Auswahl aus den Ergebnissen**.

Der Schieberegler "Filter Empfindlichkeit" in den Einstellungen lässt sich nicht bewegen!
-----------------------------------------------------------------------------------------

Dieser Schieberegler ist nur für Scantypen relevant, die "Unschärfe" unterstützen. Viele Scantypen,
etwa der Typ "Inhalt", unterstützen nur exakte Übereinstimmungen. Wenn diese Typen ausgewählt
sind, ist der Schieberegler deaktiviert.

Auf manchen Betriebssystemen ist schwerer zu erkennen als auf anderen, dass er deaktiviert ist, aber
wenn Sie den Schieberegler nicht bewegen können, bedeutet das, dass diese Einstellung für Ihren
aktuellen Scantyp keine Rolle spielt.

Ich habe versucht, meine Duplikate in den Papierkorb zu verschieben, aber dupeGuru sagt mir, dass das nicht geht. Warum? Was kann ich tun?
------------------------------------------------------------------------------------------------------------------------------------------

Meistens liegt der Grund, warum dupeGuru Dateien nicht in den Papierkorb verschieben kann, in den
Dateiberechtigungen. Sie benötigen *Schreibrechte* für die Dateien, die Sie in den Papierkorb
verschieben möchten.

Wenn dupeGuru Ihnen nach dem Korrigieren Ihrer Berechtigungen immer noch Probleme bereitet,
aktivieren Sie die Option "Ohne Papierkorb löschen", die Ihnen beim Verschieben in den
Papierkorb angeboten wird. Dadurch werden die Dateien nicht in den Papierkorb verschoben, sondern
sofort gelöscht. In manchen Fällen, zum Beispiel auf Netzwerkspeichern (NAS), hat das bekanntermaßen
funktioniert, wenn das normale Löschen nicht funktionierte.

Warum ist der Inhalts-Scan im Bild-Modus so langsam?
----------------------------------------------------

Diese Scanmethode unterscheidet sich stark von den anderen Methoden. Sie kann doppelte Fotos
erkennen, auch wenn sie nicht genau gleich sind. Diese sehr praktische Fähigkeit hat ihren Preis:
Zeit. Jedes Bild muss einzeln und unscharf mit allen anderen verglichen werden, und das kostet viel
Rechenleistung.

Wenn Sie nur exakte Duplikate finden müssen, verwenden Sie einfach den Standard-Modus von dupeGuru
mit der Scanmethode Inhalt. Wenn Ihre Fotos EXIF-Tags haben, können Sie auch die Scanmethode "EXIF"
ausprobieren, die viel schneller ist.

Wo befinden sich die Benutzerdateien?
-------------------------------------

Aus irgendeinem Grund möchten Sie die Benutzerdateien von dupeGuru (Debug-Protokolle, Caches usw.)
entfernen oder bearbeiten. Wo sie sich befinden, hängt von Ihrer Plattform ab:

* Linux: ``~/.local/share/data/Hardcoded Software/dupeGuru``
* Mac OS X: ``~/Library/Application Support/dupeGuru``

Die Einstellungen werden an anderer Stelle gespeichert:

* Linux: ``~/.config/Hardcoded Software/dupeGuru.conf``
* Mac OS X: Im eingebauten System ``defaults``, als ``com.hardcoded-software.dupeguru``

.. _GitHub: https://github.com/carlbyington2/dupeguru
.. _ein Issue zu eröffnen: https://github.com/carlbyington2/dupeguru/issues
