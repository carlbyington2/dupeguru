Zu dupeGuru beitragen
=====================

dupeGuru begann als Shareware (und damit proprietär), daher fehlt ihm eine Tradition des
Gemeinschaftsaufbaus. Es `ist schon länger Open Source`_, und obwohl ich ("ich" ist Virgil
Dupras, der Autor der Software) mir immer gewünscht habe, dass außer mir noch andere Leute an
dupeGuru arbeiten, ist es mir nicht gelungen, sie dafür zu gewinnen.

Seit Ende 2013 stecke ich viel Arbeit in die
:doc:`Entwicklerdokumentation </developer/index>` von dupeGuru, und ich nehme meine Verpflichtung,
eine Gemeinschaft rund um dieses Projekt aufzubauen, nun ernster.

Also: Was auch immer Ihre Fähigkeiten sind, wenn Sie Interesse haben, zu dupeGuru beizutragen, tun
Sie es bitte. Normalerweise sollte diese Dokumentation für den Einstieg genügen, aber falls nicht,
eröffnen Sie **bitte** eine Diskussion unter https://github.com/carlbyington2/dupeguru/discussions.
Falls Sie in irgendeiner Situation gerne beitragen möchten, aber Zweifel Sie davon abhalten,
weiterzumachen, kontaktieren Sie mich bitte. Ich verbringe die Zeit viel lieber damit, mit Ihnen
herauszufinden, ob (und wie) Sie beitragen können, als die Gelegenheit zu verpassen.

Entwicklungsprozess
-------------------

* `Quellcode-Repository`_
* `Issue-Tracker`_

Der Quellcode von dupeGuru liegt auf GitHub und wird daher in einem Git-Repository verwaltet. Es
sollte jederzeit möglich sein, einen frischen Checkout des Branches ``master`` anhand der
Anleitung in der Datei ``README.md`` im Wurzelverzeichnis des Projekts aus dem Quellcode zu bauen.
Wenn das nicht klappt, ist es ein Fehler. Bitte melden Sie ihn.

``master`` ist der Hauptentwicklungszweig und enthält daher das, was in das nächste
Feature-Release aufgenommen wird. Bei Bedarf erstellen wir Wartungszweige für Fehlerbehebungen
des aktuellen Feature-Releases.

Wenn eine große Funktion implementiert wird, kann sie einen eigenen Branch bekommen, bis sie
stabil genug ist, um in ``master`` zusammengeführt zu werden.

Jedes Release wird getaggt, wobei der Tag-Name die Edition (bei alten Versionen) und die Version
enthält. Zum Beispiel ist Release 6.6.0 von dupeGuru ME als ``me6.6.0`` getaggt. Neuere Releases
werden nur mit der Versionsnummer getaggt (weil es keine Editionen mehr gibt), zum Beispiel
``4.0.0``.

Wenn Sie das Bauen der Software hinter sich haben, sollte die
:doc:`Entwicklerdokumentation </developer/index>` genügen, um mit der eigentlichen Entwicklung zu
beginnen. Andererseits ist eine gute Dokumentation eine sehr schwierige Aufgabe, und im Fall von
dupeGuru gab es diese Dokumentation bis spät im Projekt praktisch nicht, daher ist sie immer noch
lückenhaft.

Ich bin jedoch entschlossen, diese Situation zu verbessern. Wenn Ihnen also passende Dokumentation
fehlt, um etwas an diesem Code zu verstehen, kontaktieren Sie mich bitte.

Aufgaben für Nicht-Entwickler
-----------------------------

**Issues erstellen und kommentieren**. Die mit Abstand nützlichste Art, wie ein Benutzer, der kein
Entwickler ist, zu einem Softwareprojekt beitragen kann, ist die gründliche Dokumentation eines
Fehlers oder eines Funktionswunsches. Meistens bekommen wir als Entwickler E-Mails wie "die App
stürzt ab", und wir verbringen viel Zeit damit, die Ursache des Fehlers herauszufinden. Indem Sie
Art und Umstände eines Absturzes genau beschreiben (das lernt man mit der Erfahrung als Benutzer,
der Fehler meldet), helfen Sie den Entwicklern ungemein, mehr als Sie ahnen.

Dasselbe gilt für Funktionswünsche. Die Beschreibung eines Funktionswunsches, bei der bereits
darüber nachgedacht wurde, wie sich die Funktion in das aktuelle Design einfügen würde, ist für
Entwickler wertvoll und hilft ihnen, einen klaren Fahrplan für das Projekt festzulegen.

Auch wenn Sie kein Entwickler sind, können Sie also jederzeit ein GitHub-Konto anlegen und Issues
erstellen oder kommentieren. Ihr Beitrag wird sehr geschätzt.

**Dokumentation**. Das ist etwas kniffliger, weil die Dokumentation von dupeGuru in einer recht
komplexen Auszeichnungssprache geschrieben ist, `Sphinx`_ (basierend auf `reST`_). Um ordentlich an
der Dokumentation zu arbeiten, müssen Sie diese Sprache beherrschen. Ich glaube nicht, dass es für
einen Nicht-Entwickler unmöglich ist, diese Sprache zu lernen, aber es kann eine abschreckende
Aufgabe sein.

Wenn es sich allerdings um eine kleine Änderung an der Dokumentation handelt, hindert Sie nichts
daran, ein Issue zu eröffnen (es gibt ein Label für Dokumentations-Issues, daher ist diese Art von
Issue im Tracker angebracht), das die vorgeschlagene Änderung beschreibt, und ich nehme die Änderung
gerne selbst vor (sofern sie sinnvoll ist, natürlich).

Selbst wenn Sie einen größeren Beitrag zur Dokumentation leisten möchten, würde es mir
wahrscheinlich nichts ausmachen, die Formatierung selbst zu übernehmen. In diesem Fall ist es aber
besser, mich zuerst zu kontaktieren, damit wir uns einig sind, was der Dokumentation hinzugefügt
werden soll.

**Übersetzung**. Eine neue Übersetzung zu erstellen oder eine bestehende zu verbessern, ist eine
sehr gute Möglichkeit, zu dupeGuru beizutragen.

.. _ist schon länger Open Source: https://www.hardcoded.net/articles/free-as-in-speech-fair-as-in-trade
.. _Quellcode-Repository: https://github.com/carlbyington2/dupeguru
.. _Issue-Tracker: https://github.com/carlbyington2/issues
.. _Sphinx: http://sphinx-doc.org/
.. _reST: http://en.wikipedia.org/wiki/ReStructuredText
