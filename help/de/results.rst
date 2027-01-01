Ergebnisse
==========

.. contents::

Wenn dupeGuru mit der Suche nach Duplikaten fertig ist, zeigt es seine Ergebnisse in Form einer Liste von Duplikatgruppen an.

Über Duplikatgruppen
--------------------

Eine Duplikatgruppe ist eine Gruppe von Dateien, die alle zueinander passen. Jede Gruppe hat eine **Referenzdatei** und eine oder mehrere **Duplikatdateien**. Die Referenzdatei ist die erste Datei der Gruppe. Ihr Markierungsfeld ist deaktiviert. Darunter, eingerückt, stehen die Duplikatdateien.

Sie können Duplikatdateien markieren, aber standardmäßig können Sie die Referenzdatei einer Gruppe nicht markieren. Das ist eine Sicherheitsmaßnahme, die verhindert, dass dupeGuru nicht nur die Duplikate, sondern auch deren Referenz löscht. Das wollen Sie sicher nicht, oder?

Wenn alle Dateien einer Gruppe weg sollen, kreuzen Sie **Markieren von Referenzen erlauben** an, in der Leiste über den Ergebnissen oder im Menü **Ansicht**; dupeGuru merkt sich die Wahl. Referenzdateien erhalten dann ebenfalls ein Markierungsfeld, und eine markierte Referenz wird durchgestrichen angezeigt. Sie markieren eine Referenz, indem Sie auf ihr Markierungsfeld klicken oder sie auswählen und die **Leertaste** drücken. **Alles markieren** und **Markierung umkehren** lassen Referenzen weiterhin unberührt, und **Nichts markieren** hebt ihre Markierung auf. Eine Datei aus einem Referenzordner kann nie markiert werden. Vor dem Löschen, Verschieben oder Kopieren markierter Dateien, die Referenzen enthalten, fragt dupeGuru nach einer Bestätigung, und gelöschte Dateien können nicht durch Links ersetzt werden, solange Referenzen markiert sind. Wenn eine Referenz gelöscht oder verschoben wird, nimmt die nächste Datei ihrer Gruppe die Referenzposition ein, unmarkiert.

Welche Dateien Referenzen und welche Duplikate sind, wird zuerst durch den Zustand ihres Ordners bestimmt. Eine Datei aus einem Referenzordner ist in einer Duplikatgruppe immer die Referenz. Stammen alle Dateien aus normalen Ordnern, bestimmt die Größe, welche Datei die Referenz einer Duplikatgruppe ist. dupeGuru geht davon aus, dass Sie immer die größte Datei behalten möchten, daher nehmen die größten Dateien die Referenzposition ein.

Haben Dateien dieselbe Größe, wie immer bei einem Inhalts-Scan, bevorzugt dupeGuru als Referenz eine Datei, deren Name nicht „copy“ enthält, dann eine, deren Name nicht der Name einer anderen Datei mit angehängter Zahl ist (wie bei „photo (2)“), dann die im tiefer liegenden Ordner und schließlich die erste nach Pfad.

Eine Gruppe hat nur eine Datei aus einem Referenzordner, da zwei Referenzdateien nie zueinander passen. Sind mehrere Dateien aus Referenzordnern untereinander und mit einem Duplikat identisch, behält die Gruppe die erste davon nach Pfad, in alphabetischer Reihenfolge ihrer vollständigen Pfade, und lässt die anderen aus den Ergebnissen weg. Diese anderen Referenzdateien gehen nicht verloren und werden nicht markiert; sie erscheinen einfach nicht, weil die angezeigte Referenz bereits für alle steht.

Sie können die Referenzdatei einer Gruppe manuell ändern. Wählen Sie dazu die Duplikatdatei aus, die Sie
zur Referenz befördern möchten, und klicken Sie auf **Aktionen-->Mache Auswahl zur Referenz**.

Ergebnisse überprüfen
---------------------

Obwohl Sie einfach auf **Markieren-->Alles markieren** und dann auf **Aktionen-->Verschiebe Markierte in den Papierkorb...** klicken können, um schnell alle Duplikate in Ihren Ergebnissen zu löschen, wird immer empfohlen, alle Duplikate vor dem Löschen zu überprüfen.

Um Ihnen beim Überprüfen der Ergebnisse zu helfen, können Sie auf **Details** klicken, um das **Detailfenster** aufzurufen. Dieses Fenster zeigt alle Details der aktuell ausgewählten Datei sowie die Details ihrer Referenz. Das ist sehr praktisch, um schnell festzustellen, ob ein Duplikat wirklich ein Duplikat ist. Sie können auch auf eine Datei doppelklicken, um sie mit der zugehörigen Anwendung zu öffnen.

Wenn Sie mehr falsche als echte Duplikate haben (wenn Ihre Filterempfindlichkeit sehr niedrig ist), gehen Sie am besten so vor: Überprüfen Sie die Duplikate, markieren Sie die echten Duplikate und klicken Sie dann auf **Aktionen-->Verschiebe Markierte in den Papierkorb...**. Wenn Sie mehr echte als falsche Duplikate haben, können Sie stattdessen alle falschen Duplikate markieren und **Aktionen-->Entferne Markierte aus den Ergebnissen** verwenden.

Markieren und Auswählen
-----------------------

Ein **markiertes** Duplikat ist ein Duplikat, in dessen kleinem Kästchen daneben ein Häkchen steht. Ein **ausgewähltes** Duplikat ist ein hervorgehobenes Duplikat. Mehrfachauswahlen funktionieren in dupeGuru auf die übliche Weise (Klick mit Umschalt/Befehl/Strg). Sie können den Markierungsstatus aller ausgewählten Duplikate umschalten, indem Sie die **Leertaste** drücken.

Verknüpfte Dateien
------------------

Manche Dateien in den Ergebnissen sind keine einfachen Kopien: Es sind Hardlinks, Ziele symbolischer Links oder Dateien, die über einen verknüpften Ordner erreicht wurden. Eine davon zu löschen bewirkt nicht dasselbe wie das Löschen einer Kopie, daher kennzeichnet dupeGuru ihre Zeilen mit einem kleinen Symbol rechts in der Markierungsspalte:

* **Zwei überlappende Seiten**: Die Datei ist ein Hardlink, eine Datei mit mehreren Namen. Ihr Speicherplatz wird erst freigegeben, wenn ihr letzter Name gelöscht wird; sie als Duplikat ihrer anderen Namen zu löschen, gibt also nichts frei.
* **Ein Pfeil, der auf eine Seite zeigt**: Ein symbolischer Link in den gescannten Ordnern zeigt auf diese Datei. Wird die Datei gelöscht oder verschoben, ist dieser Link defekt. Die symbolischen Links selbst erscheinen nie in den Ergebnissen.
* **Ein Ordner mit einem Pfeil**: Die Datei wurde über einen verknüpften Ordner erreicht, einen symbolischen Link (oder unter Windows eine Verzeichnisverbindung) auf einen Ordner. dupeGuru führt eine solche Datei nur einmal auf, siehe :doc:`folders`.

Trifft mehr als eines davon auf eine Datei zu, zeigt sie das erste Symbol der Liste.

Bewegen Sie den Mauszeiger über das Symbol, um einen Tooltip mit den anderen Pfaden der Datei zu sehen: den anderen Zeilen ihrer Gruppe, die dieselbe Datei sind, ihren anderen Namen als Hardlink, den symbolischen Links auf sie oder dem verknüpften Ordner, über den sie erreicht wurde, und wohin dieser Ordner führt. Die anderen Namen eines Hardlinks lassen sich nur unter Windows auflisten; anderswo nennt der Tooltip ihre Anzahl.

Zeilen einer Gruppe, die dieselbe Datei sind, haben Symbole derselben Farbe, und jede solche Menge in einer Gruppe hat ihre eigene Farbe. Ein graues Symbol bedeutet, dass die Datei nur mit Dateien außerhalb ihrer Gruppe verknüpft ist.

Vorsicht, wenn zwei Zeilen einer Gruppe dieselbe Datei sind. Bei einem Hardlink lässt das Löschen eines Namens die Datei unter ihren anderen Namen bestehen und gibt keinen Platz frei. Ergebnisse, die von einer älteren Version von dupeGuru gespeichert wurden, können eine Datei außerdem zweimal aufführen, einmal unter ihrem eigenen Pfad und einmal über einen verknüpften Ordner: Dann sind beide Zeilen die eine Datei, und wer eine von beiden löscht, löscht die einzige Kopie. Prüfen Sie vor dem Löschen, dass das, was Sie behalten, eine eigene Datei ist und nicht ein anderer Name oder ein anderer Pfad der Datei, die Sie löschen.

Nur Duplikate anzeigen
----------------------

Wenn dieser Modus aktiviert ist, werden die Duplikate ohne ihre jeweilige Referenzdatei angezeigt. Sie können diese Liste wie im normalen Modus auswählen, markieren und sortieren.

Im normalen Modus sind die Ergebnisse von dupeGuru nach der **Referenzdatei** der Duplikatgruppen sortiert. Wenn Sie also zum Beispiel alle Duplikate mit der Erweiterung „exe“ markieren möchten, können Sie die Ergebnisse nicht einfach nach „Typ“ sortieren, um alle exe-Duplikate beieinander zu haben, denn eine Gruppe kann aus Dateien mehrerer Typen bestehen. Hier kommt der Modus Nur Duplikate anzeigen ins Spiel. Um alle Ihre „exe“-Duplikate zu markieren, müssen Sie nur:

* Den Modus Nur Duplikate anzeigen aktivieren.
* Die Spalte „Typ“ über das Menü „Spalten“ hinzufügen.
* Auf diese Spalte „Typ“ klicken, um die Liste nach Typ zu sortieren.
* Das erste Duplikat vom Typ „exe“ suchen.
* Es auswählen.
* Die Liste nach unten scrollen, um das letzte Duplikat vom Typ „exe“ zu finden.
* Die Umschalttaste gedrückt halten und darauf klicken.
* Die Leertaste drücken, um alle ausgewählten Duplikate zu markieren.

Dateien im Ordner
-----------------

Die Spalte „Anzahl der Dateien im Ordner“, die Sie über das Menü „Spalten“ hinzufügen können, zeigt für den Ordner jeder Datei zwei Zahlen: wie viele seiner Dateien in den Ergebnissen sind, Referenzdateien eingeschlossen, und wie viele Dateien er auf dem Datenträger insgesamt enthält, etwa „5 / 19“. „Anzahl der Dateien im Ordner (inkl. Unterordner)“ zählt bei beiden Zahlen auch die Dateien in den Ordnern darunter. Ein Ordner, der nicht gelesen werden kann, zeigt „?“ als zweite Zahl. Die Ordner werden gelesen, wenn eine Spalte sie zum ersten Mal anzeigt, und ein Ordner wird erneut gelesen, nachdem dupeGuru darin Dateien gelöscht, verschoben oder hineinkopiert hat; bei einem Ordner mit vielen Unterordnern kann das Zählen einen Moment dauern.

Das Sortieren nach einer der beiden Spalten bringt die Dateien der Ordner mit den meisten Duplikaten zusammen. Mit „Anzahl der Dateien im Ordner mit Prozentanteil anzeigen“ im Menü „Spalten“ zeigt jede Zählung zuerst den Anteil des Ordners, der in den Ergebnissen ist, etwa „26% (5/19)“, und sortiert wird nach diesem Anteil. Gezählt werden die gesamten Ergebnisse, unabhängig vom angewendeten Filter, und im Modus Delta-Werte bleiben die Zahlen absolut; dort sind sie orange, wenn sie von denen der Referenz abweichen.

.. _deltavalues:

Delta-Werte
-----------

Wenn Sie diesen Schalter einschalten, zeigen numerische Spalten den Wert relativ zur Referenz des Duplikats
statt der absoluten Werte an. Diese Delta-Werte werden außerdem in einer anderen
Farbe, Orange, angezeigt, damit Sie sie leicht erkennen. Wenn zum Beispiel ein Duplikat 1,2 MB groß ist und seine Referenz
1,4 MB, zeigt die Spalte Größe -0,2 MB an.

Außerdem werden auch nicht-numerische Werte orange angezeigt, wenn ihr Wert von dem ihrer
Referenz abweicht, und bleiben schwarz, wenn der Wert gleich ist. Zusammen mit dem Sortieren nach Spalten im Modus Nur Duplikate anzeigen
ermöglicht dies ein sehr leistungsfähiges Filtern nach dem Scan.

Nur Duplikate und Delta-Werte
-----------------------------

Der Modus Nur Duplikate anzeigen entfaltet seine wahre Stärke, wenn Sie ihn bei eingeschaltetem Schalter Delta-Werte verwenden.
Wenn Sie ihn einschalten, werden relative statt absoluter Werte angezeigt. Wenn Sie also zum Beispiel
alle Duplikate aus Ihren Ergebnissen entfernen möchten, die mehr als 300 KB von ihrer
Referenz abweichen, können Sie die Ergebnisse im Modus Nur Duplikate nach Größe sortieren, alle Duplikate unter -300 in der
Spalte Größe auswählen, sie löschen und dann dasselbe mit den Duplikaten über 300 am Ende der Liste tun.

Dasselbe gilt für nicht-numerische Werte: Wenn Nur Duplikate anzeigen und Delta-Werte gleichzeitig aktiviert sind,
gruppiert das Sortieren nach Spalten die Zeilen danach, ob sie orange sind oder nicht. Beispiel: Sie haben einen Inhalts-Scan
durchgeführt, möchten aber nur Duplikate löschen, die denselben Dateinamen haben? Sortieren Sie nach Dateiname,
und alle Duplikate, deren Dateiname mit dem der Referenz übereinstimmt, werden zusammen gruppiert,
wobei ihr Wert schwarz ist.

Sie können es auch verwenden, um die Referenzpriorität Ihrer Duplikatliste zu ändern. Bei einem neuen
Scan ist, wenn es keine Referenzordner gibt, die Referenzdatei jeder Gruppe die größte Datei. Wenn
Sie das ändern möchten, zum Beispiel auf die neueste Änderungszeit, können Sie die Ergebnisse im Modus Nur Duplikate
**absteigend** nach Änderungszeit sortieren, alle Duplikate mit einem Delta-Wert der Änderungszeit
größer als 0 auswählen und auf **Mache Auswahl zur Referenz** klicken. Die Sortierung muss
absteigend sein, weil, wenn 2 Dateien derselben Duplikatgruppe ausgewählt sind,
beim Klick auf **Mache Auswahl zur Referenz** nur die erste in der Liste zur
Referenz gemacht und die andere ignoriert wird. Und da Sie die zuletzt geänderte Datei als Referenz wollen,
stellt die absteigende Sortierung sicher, dass der erste Eintrag der Liste die zuletzt
geänderte Datei ist.

Filtern
-------

dupeGuru unterstützt das Filtern nach dem Scan. Damit können Sie Ihre Ergebnisse eingrenzen, um Aktionen
auf eine Teilmenge davon anzuwenden. Zum Beispiel könnten Sie mit dem Filter leicht alle Duplikate markieren,
deren Dateiname „copy“ enthält.

Um die Filterfunktion zu verwenden, geben Sie Ihren Filter in das Suchfeld „Filter“ oben rechts
im Ergebnisfenster ein. Was Sie in dieses Feld eingeben, wird auf den *gesamten Pfad* jedes
Duplikats in den Ergebnissen angewendet. Es werden nur *Gruppen* von Duplikaten angezeigt, die mindestens ein Duplikat enthalten, das zum Filter passt.

Bei Gruppen, in denen nicht alle Duplikate zum Filter passen, zeigen wir trotzdem alle Duplikate
der Gruppe an. Nicht passende Duplikate sind jedoch im „Referenzmodus“. Daher können Sie
Aktionen wie „Alles markieren“ ausführen und sicher sein, nur gefilterte Duplikate zu markieren.

Um zu den ungefilterten Ergebnissen zurückzukehren, leeren Sie das Feld oder klicken Sie auf das „X“.

Im einfachen Modus (dem Standardmodus) ist alles, was Sie als Filter eingeben, die Zeichenkette, mit der
tatsächlich gefiltert wird, mit Ausnahme eines Platzhalters: **\***. Wenn Sie also „[*]“ als
Filter eingeben, passt er auf alles, was eckige Klammern [] enthält, egal was zwischen diesen Klammern steht.

Für fortgeschritteneres Filtern können Sie „Nutze reguläre Ausdrücke beim Filtern“ einschalten. Die Filterfunktion
verwendet dann **reguläre Ausdrücke**. Ein regulärer Ausdruck ist eine Sprache zum Abgleichen von Text.
Diese zu erklären, würde den Rahmen dieses Dokuments sprengen. Ein guter Ort, um sie zu lernen, ist
`regular-expressions.info`_.

Die Groß- und Kleinschreibung wird sowohl im einfachen als auch im Regex-Modus nicht beachtet.

Damit der Filter passt, muss Ihr regulärer Ausdruck nicht auf den ganzen Dateinamen passen; er muss nur
eine Zeichenkette enthalten, die auf den Ausdruck passt.

Menü Datei
-----------
**Speichere Ergebnisse...**
    Speichert die aktuellen Ergebnisse in einer lokalen Datei.

**Exportiere als HTML...:**
    Nimmt die aktuellen Ergebnisse und erstellt daraus eine HTML-Datei. Die
    Spalten, die beim Klick auf diese Schaltfläche sichtbar sind, sind die Spalten in der XHTML-Datei.
    Die Datei wird automatisch in Ihrem Standardbrowser geöffnet.

**Exportiere als CSV...:**
    Nimmt die aktuellen Ergebnisse und erstellt daraus eine CSV-Datei. Die
    Spalten, die beim Klick auf diese Schaltfläche sichtbar sind, sind die Spalten in der XHTML-Datei.
    Die Datei wird automatisch in Ihrem Standardbrowser geöffnet.

Menü Aktionen
-------------

**Verschiebe Markierte in den Papierkorb...:**
    Schickt natürlich alle markierten Duplikate in den Papierkorb. Bevor es losgeht,
    werden Ihnen die Lösch-Optionen angezeigt (siehe unten).
**Verschiebe Markierte nach...:**
    Fragt Sie nach einem Ziel und verschiebt dann alle markierten Dateien an dieses
    Ziel. Der Pfad der Quelldatei wird im Ziel möglicherweise neu erstellt, abhängig von der
    Einstellung „Kopieren und Verschieben“.
**Kopiere Markierte nach...:**
    Fragt Sie nach einem Ziel und kopiert dann alle markierten Dateien an dieses
    Ziel. Der Pfad der Quelldatei wird im Ziel möglicherweise neu erstellt, abhängig von der
    Einstellung „Kopieren und Verschieben“.
**Entferne Markierte aus den Ergebnissen:**
    Entfernt alle markierten Duplikate aus den Ergebnissen. Die eigentlichen Dateien werden
    nicht angetastet und bleiben, wo sie sind.
**Entferne Auswahl aus den Ergebnissen:**
    Entfernt alle ausgewählten Duplikate aus den Ergebnissen. Beachten Sie, dass alle
    ausgewählten Referenzdateien ignoriert werden; mit dieser Aktion können nur Duplikate entfernt werden.
**Füge Auswahl der Ausnahmeliste hinzu:**
    Entfernt zuerst alle ausgewählten Duplikate aus den Ergebnissen und
    fügt dann die Übereinstimmung zwischen diesem Duplikat und der aktuellen Referenz der Ausnahmeliste hinzu. Diese Übereinstimmung
    taucht bei weiteren Scans nicht mehr auf. Das Duplikat selbst kann wiederkommen, wird dann aber
    mit einer anderen Referenzdatei abgeglichen. Sie können die Ausnahmeliste leeren, indem Sie sie über das
    Menü „Ansicht“ anzeigen und dann die Schaltfläche „Liste leeren“ verwenden.
**Mache Auswahl zur Referenz:**
    Befördert alle ausgewählten Duplikate zur Referenz. Gehört ein Duplikat
    zu einer Gruppe, deren Referenzdatei aus einem Referenzordner stammt (blau dargestellt), wird für dieses
    Duplikat keine Aktion ausgeführt. Sind mehrere Duplikate derselben Gruppe
    ausgewählt, wird nur das erste jeder Gruppe befördert.
**Öffne Auswahl mit Standard-Anwendung:**
    Öffnet die Datei mit der Anwendung, die mit dem Typ der ausgewählten Datei verknüpft ist.
**Öffne den Über-Ordner der Auswahl:**
    Öffnet den Ordner, der die ausgewählte Datei enthält.
**Eigenen Befehl ausführen:**
    Ruft die externe Anwendung auf, die Sie in Ihren Einstellungen festgelegt haben, und übergibt die aktuelle Auswahl
    als Argumente. Enthält die Auswahl Referenzdateien, bei denen **%d** und
    **%r** dieselbe Datei sind, fragt dupeGuru zuerst nach einer Bestätigung.
**Auswahl umbenennen:**
    Fragt Sie nach einem neuen Namen und benennt dann die ausgewählte Datei um.

Lösch-Optionen
--------------

Diese Optionen beeinflussen, wie das Löschen von Duplikaten abläuft. Meistens müssen Sie
keine davon aktivieren.

**Verlinke gelöschte Dateien:**
    Die gelöschten Dateien werden durch einen Link auf die Referenzdatei ersetzt. Sie können wählen, ob sie
    durch einen `Symlink`_ oder einen `Hardlink`_ ersetzt werden. Am besten lesen Sie die vollständigen
    Wikipedia-Seiten dazu, um eine fundierte Entscheidung zu treffen, aber kurz gesagt ist ein Symlink eine Verknüpfung zum
    Pfad der Datei. Wird die Originaldatei gelöscht oder verschoben, ist der Link defekt. Ein Hardlink ist ein
    Link auf die Datei *selbst*. Dieser Link ist so gut wie eine „echte“ Datei. Erst wenn *alle* Hardlinks auf eine
    Datei gelöscht sind, wird die Datei selbst gelöscht.

    Unter OSX und Linux wird diese Funktion vollständig unterstützt, unter Windows ist es etwas komplizierter.
    Windows XP unterstützt sie nicht, Vista und neuer jedoch schon. Damit die Funktion funktioniert,
    muss dupeGuru allerdings mit Administratorrechten laufen.

**Ohne Papierkorb löschen:**
    Statt Dateien in den Papierkorb zu schicken, werden sie direkt gelöscht. Dies dient
    der Fehlerbehebung, und normalerweise müssen Sie es nicht aktivieren, es sei denn, dupeGuru hat Probleme,
    Dateien normal zu löschen, was beim Löschen von Dateien auf einem Netzwerkspeicher (NAS)
    vorkommen kann.

.. _regular-expressions.info: http://www.regular-expressions.info
.. _Hardlink: http://en.wikipedia.org/wiki/Hard_link
.. _Symlink: http://en.wikipedia.org/wiki/Symbolic_link
