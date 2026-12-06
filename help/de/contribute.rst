Zu dupeGuru beitragen
=====================

dupeGuru begann als Shareware (also proprietär) und hat daher keine Tradition im
Aufbau einer Gemeinschaft. Es ist schon seit einiger Zeit `Open Source geworden`_, und obwohl ich („ich“ bin Virgil
Dupras, der Autor der Software) mir immer gewünscht habe, dass außer mir noch andere Leute an dupeGuru arbeiten, ist es mir
nicht gelungen, sie dafür zu gewinnen.

Seit Ende 2013 stecke ich viel Mühe in die
:doc:`Entwicklerdokumentation </developer/index>` von dupeGuru, und ich nehme mein Vorhaben, eine
Gemeinschaft um dieses Projekt aufzubauen, ernster.

Wenn Sie also, ganz gleich welche Fähigkeiten Sie haben, Interesse daran haben, zu dupeGuru beizutragen, dann tun Sie es bitte. Normalerweise
sollte diese Dokumentation für den Einstieg genügen, aber wenn nicht, dann eröffnen Sie **bitte**
eine Diskussion unter https://github.com/carlbyington2/dupeguru/discussions.  Wenn Sie in irgendeiner Situation
gern beitragen würden, aber Zweifel Sie davon abhalten, weiterzumachen, nehmen Sie bitte Kontakt mit mir auf.
Ich verbringe die Zeit viel lieber damit, mit Ihnen herauszufinden, ob (und wie) Sie beitragen können, als
zu riskieren, diese Gelegenheit zu verpassen.

Entwicklungsprozess
-------------------

* `Quellcode-Repository`_
* `Issue-Tracker`_

Der Quellcode von dupeGuru liegt auf GitHub und wird daher in einem Git-Repository verwaltet. Sie sollten jederzeit
in der Lage sein, einen frischen Checkout des Branches ``master`` aus den Quellen zu bauen, und zwar nach den Anweisungen in der
Datei ``README.md`` im Stammverzeichnis dieses Projekts. Wenn das nicht geht, ist das ein Fehler. Bitte melden Sie ihn.

``master`` ist der Hauptentwicklungszweig und repräsentiert daher, was in die
nächste Funktionsversion aufgenommen wird. Bei Bedarf erstellen wir Wartungszweige für Fehlerkorrekturen der aktuellen
Funktionsversion.

Bei der Umsetzung einer großen Funktion kann es vorkommen, dass sie einen eigenen Branch erhält, bis
sie stabil genug ist, um in ``master`` zusammengeführt zu werden.

Jede Version wird getaggt, wobei der Tag-Name die Edition (bei alten Versionen) und die Versionsnummer enthält.
Zum Beispiel ist Version 6.6.0 von dupeGuru ME mit ``me6.6.0`` getaggt. Neuere Versionen werden nur
mit der Versionsnummer getaggt (weil es keine Editionen mehr gibt), zum Beispiel ``4.0.0``.

Sobald Sie die Software bauen können, sollte die :doc:`Entwicklerdokumentation </developer/index>`
genügen, um mit der eigentlichen Entwicklung zu beginnen. Andererseits ist eine gute Dokumentation eine sehr
schwierige Aufgabe, und im Fall von dupeGuru gab es diese Dokumentation bis spät im Projekt praktisch nicht,
daher ist sie noch lückenhaft.

Ich bin jedoch entschlossen, diese Situation zu verbessern. Wenn Ihnen also die nötige
Dokumentation fehlt, um etwas an diesem Code zu verstehen, nehmen Sie bitte Kontakt mit mir auf.

Aufgaben für Nicht-Entwickler
-----------------------------

**Issues erstellen und kommentieren**. Der mit Abstand nützlichste Weg, wie ein Benutzer, der kein Entwickler ist,
zu einem Softwareprojekt beitragen kann, ist, einen Fehler oder einen Funktionswunsch gründlich zu dokumentieren. Meistens
bekommen wir als Entwickler E-Mails wie „die App stürzt ab“, und wir verbringen viel Zeit
damit, die Ursache dieses Fehlers herauszufinden. Indem Sie Art und Umstände eines Absturzes gut beschreiben
(das lernt man mit der Erfahrung als Benutzer, der Fehler meldet), helfen Sie den Entwicklern so enorm,
dass Sie es sich gar nicht vorstellen können.

Dasselbe gilt für Funktionswünsche. Beschreibungen von Funktionswünschen, bei denen bereits darüber nachgedacht wurde,
wie sich eine solche Funktion in das aktuelle Design einfügen würde, sind für Entwickler wertvoll
und helfen ihnen, einen klaren Fahrplan für das Projekt zu entwickeln.

Auch wenn Sie kein Entwickler sind, können Sie also jederzeit ein GitHub-Konto eröffnen und Issues erstellen oder kommentieren.
Ihr Beitrag wird sehr geschätzt.

**Dokumentation**. Das ist etwas kniffliger, weil die Dokumentation von dupeGuru in einer ziemlich
komplexen Auszeichnungssprache geschrieben ist, `Sphinx`_ (basierend auf `reST`_). Um richtig an der Dokumentation zu arbeiten,
müssen Sie diese Sprache kennen. Ich glaube nicht, dass es für einen Nicht-Entwickler unmöglich ist, diese Sprache zu lernen,
aber es könnte eine abschreckende Aufgabe sein.

Wenn es sich jedoch um eine kleine Änderung an der Dokumentation handelt, hindert Sie nichts daran, ein
Issue zu eröffnen (es gibt ein Label für Dokumentations-Issues, daher ist diese Art von Issue im
Tracker angebracht), in dem Sie die vorgeschlagene Änderung beschreiben, und ich nehme die Änderung gern selbst vor (sofern
sie sinnvoll ist, natürlich).

Auch wenn Sie einen größeren Beitrag zur Dokumentation leisten möchten, hätte ich wahrscheinlich nichts dagegen,
die Formatierung selbst zu übernehmen. In diesem Fall ist es aber besser, mich zuerst zu kontaktieren, um sicherzustellen, dass wir
uns einig sind, was der Dokumentation hinzugefügt werden soll.

**Übersetzung**. Eine Übersetzung zu erstellen oder eine bestehende zu verbessern, ist ein sehr guter Weg, zu
dupeGuru beizutragen.

.. _Open Source geworden: https://www.hardcoded.net/articles/free-as-in-speech-fair-as-in-trade
.. _Quellcode-Repository: https://github.com/carlbyington2/dupeguru
.. _Issue-Tracker: https://github.com/carlbyington2/issues
.. _Sphinx: http://sphinx-doc.org/
.. _reST: http://en.wikipedia.org/wiki/ReStructuredText
