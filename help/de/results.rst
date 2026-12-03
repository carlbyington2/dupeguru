Ergebnisse
==========

.. contents::

Wenn dupeGuru mit der Suche nach Duplikaten fertig ist, zeigt es seine Ergebnisse in Form einer Liste von Duplikatgruppen an.

Über Duplikatgruppen
--------------------

Eine Duplikatgruppe ist eine Gruppe von Dateien, die alle miteinander übereinstimmen. Jede Gruppe hat eine **Referenzdatei** und eine oder mehrere **Duplikatdateien**. Die Referenzdatei ist die erste Datei der Gruppe. Ihr Markierungsfeld ist deaktiviert. Darunter, eingerückt, stehen die Duplikatdateien.

Sie können Duplikatdateien markieren, aber standardmäßig können Sie die Referenzdatei einer Gruppe nicht markieren. Das ist eine Sicherheitsmaßnahme, die verhindert, dass dupeGuru nicht nur die Duplikatdateien, sondern auch ihre Referenz löscht. Das wollen Sie doch sicher nicht, oder?

Wenn alle Dateien einer Gruppe weg sollen, aktivieren Sie **Markieren von Referenzen erlauben** in der Leiste über den Ergebnissen oder im Menü **Ansicht**; dupeGuru merkt sich diese Wahl. Referenzdateien erhalten dann ebenfalls ein Markierungsfeld, und eine markierte Referenz wird durchgestrichen angezeigt. Sie markieren eine Referenz, indem Sie auf ihr Markierungsfeld klicken oder sie auswählen und die **Leertaste** drücken. **Alles markieren** und **Markierung umkehren** lassen Referenzen weiterhin unberührt, und **Nichts markieren** hebt ihre Markierung auf. Eine Datei aus einem Referenzordner kann nie markiert werden. Bevor markierte Dateien, zu denen Referenzen gehören, gelöscht, verschoben oder kopiert werden, fragt dupeGuru nach einer Bestätigung, und gelöschte Dateien können nicht durch Links ersetzt werden, solange Referenzen markiert sind. Wenn eine Referenz gelöscht oder verschoben wird, nimmt die nächste Datei ihrer Gruppe unmarkiert die Referenzposition ein.

Welche Dateien Referenzen und welche Duplikate sind, wird zuerst durch den Zustand ihres Ordners bestimmt. Eine Datei aus einem Referenzordner ist in einer Duplikatgruppe immer die Referenz. Wenn alle Dateien aus einem normalen Ordner stammen, bestimmt die Größe, welche Datei die Referenz einer Duplikatgruppe ist. dupeGuru geht davon aus, dass Sie immer die größte Datei behalten möchten, daher nehmen die größten Dateien die Referenzposition ein.

Sie können die Referenzdatei einer Gruppe manuell ändern. Wählen Sie dazu die Duplikatdatei aus, die
Sie zur Referenz machen möchten, und klicken Sie auf **Aktionen-->Mache Auswahl zur Referenz**.

Ergebnisse überprüfen
---------------------

Obwohl Sie einfach auf **Bearbeiten-->Alles markieren** und dann auf **Aktionen-->Verschiebe Markierte in den Papierkorb** klicken können, um schnell alle Duplikatdateien in Ihren Ergebnissen zu löschen, wird immer empfohlen, alle Duplikate vor dem Löschen zu überprüfen.

Um Ihnen bei der Überprüfung der Ergebnisse zu helfen, können Sie das **Detailfenster** öffnen. Dieses Fenster zeigt alle Details der aktuell ausgewählten Datei sowie die Details ihrer Referenz. Das ist sehr praktisch, um schnell festzustellen, ob ein Duplikat wirklich ein Duplikat ist. Sie können auch auf eine Datei doppelklicken, um sie mit der zugehörigen Anwendung zu öffnen.

Wenn Sie mehr falsche als echte Duplikate haben (wenn Ihre Filter Empfindlichkeit sehr niedrig ist), gehen Sie am besten so vor: Überprüfen Sie die Duplikate, markieren Sie die echten Duplikate und klicken Sie dann auf **Aktionen-->Verschiebe Markierte in den Papierkorb**. Wenn Sie mehr echte als falsche Duplikate haben, können Sie stattdessen alle Dateien markieren, die falsche Duplikate sind, und **Aktionen-->Entferne Markierte aus den Ergebnissen** verwenden.

Markieren und Auswählen
-----------------------

Ein **markiertes** Duplikat ist ein Duplikat, bei dem das kleine Kästchen daneben ein Häkchen hat. Ein **ausgewähltes** Duplikat ist ein hervorgehobenes Duplikat. Mehrfachauswahlen werden in dupeGuru auf die übliche Weise durchgeführt (Umschalt-/Befehls-/Strg-Klick). Sie können den Markierungszustand aller ausgewählten Duplikate umschalten, indem Sie die **Leertaste** drücken.

Nur Duplikate anzeigen
----------------------

Wenn dieser Modus aktiviert ist, werden die Duplikate ohne ihre jeweilige Referenzdatei angezeigt. Sie können diese Liste genau wie im normalen Modus auswählen, markieren und sortieren.

Im normalen Modus sind die Ergebnisse von dupeGuru nach der **Referenzdatei** der Duplikatgruppen sortiert. Das bedeutet, dass Sie, wenn Sie zum Beispiel alle Duplikate mit der Erweiterung "exe" markieren möchten, die Ergebnisse nicht einfach nach "Typ" sortieren können, um alle exe-Duplikate beieinander zu haben, weil eine Gruppe aus Dateien verschiedener Typen bestehen kann. Hier kommt der Modus Nur Duplikate anzeigen ins Spiel. Um alle Ihre "exe"-Duplikate zu markieren, müssen Sie nur:

* Den Modus Nur Duplikate anzeigen aktivieren.
* Die Spalte "Typ" über das Menü "Spalten" hinzufügen.
* Auf diese Spalte "Typ" klicken, um die Liste nach Typ zu sortieren.
* Das erste Duplikat mit dem Typ "exe" suchen.
* Es auswählen.
* In der Liste nach unten scrollen, um das letzte Duplikat mit dem Typ "exe" zu finden.
* Die Umschalttaste gedrückt halten und darauf klicken.
* Die Leertaste drücken, um alle ausgewählten Duplikate zu markieren.

Dateien im Ordner
-----------------

Die Spalte "Anzahl der Dateien im Ordner", die Sie über das Menü "Spalten" hinzufügen können, zeigt, wie viele Dateien der Ergebnisse, Referenzdateien eingeschlossen, sich im selben Ordner wie die jeweilige Datei befinden. "Anzahl der Dateien im Ordner (inkl. Unterordner)" zählt auch die Dateien in den Ordnern darunter. Das Sortieren nach einer der beiden Spalten bringt die Dateien der Ordner mit den meisten Duplikaten zusammen. Die Zahlen beziehen sich auf die gesamten Ergebnisse, unabhängig von einem angewendeten Filter, und sie bleiben im Modus Delta-Werte absolut; dort sind sie orange, wenn sie von denen der Referenz abweichen.

.. _deltavalues:

Delta-Werte
-----------

Wenn Sie diesen Schalter einschalten, zeigen numerische Spalten den Wert relativ zur Referenz des
Duplikats statt der absoluten Werte an. Diese Delta-Werte werden außerdem in einer anderen Farbe,
Orange, angezeigt, damit Sie sie leicht erkennen können. Wenn zum Beispiel ein Duplikat 1,2 MB groß
ist und seine Referenz 1,4 MB, zeigt die Spalte Größe -0,2 MB an.

Außerdem werden auch nicht-numerische Werte orange angezeigt, wenn sich ihr Wert von dem ihrer
Referenz unterscheidet, und bleiben schwarz, wenn ihr Wert gleich ist. In Kombination mit der
Spaltensortierung im Modus Nur Duplikate anzeigen ermöglicht dies eine sehr leistungsfähige Filterung
nach dem Scan.

Nur Duplikate und Delta-Werte
-----------------------------

Der Modus Nur Duplikate anzeigen entfaltet seine wahre Stärke, wenn Sie ihn zusammen mit dem
eingeschalteten Schalter Delta-Werte verwenden. Wenn Sie ihn einschalten, werden relative statt
absoluter Werte angezeigt. Wenn Sie also zum Beispiel alle Duplikate aus Ihren Ergebnissen
entfernen möchten, die mehr als 300 KB von ihrer Referenz abweichen, können Sie die Ergebnisse im
Modus Nur Duplikate nach Größe sortieren, alle Duplikate unter -300 in der Spalte Größe auswählen,
sie löschen und dann dasselbe mit den Duplikaten über 300 am Ende der Liste tun.

Dasselbe gilt für nicht-numerische Werte: Wenn Nur Duplikate und Delta-Werte gleichzeitig aktiviert
sind, gruppiert die Spaltensortierung die Zeilen danach, ob sie orange sind oder nicht. Beispiel:
Sie haben einen Inhalts-Scan durchgeführt, möchten aber nur Duplikate löschen, die denselben
Dateinamen haben? Sortieren Sie nach Dateiname, und alle Duplikate, deren Dateiname mit dem der
Referenz übereinstimmt, werden zusammen gruppiert, wobei ihr Wert schwarz ist.

Sie können es auch verwenden, um die Referenzpriorität Ihrer Duplikatliste zu ändern. Wenn Sie
einen neuen Scan durchführen und es keine Referenzordner gibt, ist die Referenzdatei jeder Gruppe
die größte Datei. Wenn Sie das zum Beispiel auf den neuesten Änderungszeitpunkt ändern möchten,
können Sie die Ergebnisse im Modus Nur Duplikate in **absteigender** Reihenfolge nach
Änderungszeitpunkt sortieren, alle Duplikate mit einem Delta-Wert des Änderungszeitpunkts größer
als 0 auswählen und auf **Mache Auswahl zur Referenz** klicken. Die Sortierung muss absteigend sein,
weil, wenn beim Klick auf **Mache Auswahl zur Referenz** 2 Dateien derselben Duplikatgruppe
ausgewählt sind, nur die erste in der Liste zur Referenz gemacht und die andere ignoriert wird. Und
da die zuletzt geänderte Datei die Referenz sein soll, stellt die absteigende Sortierung sicher,
dass der erste Eintrag der Liste der zuletzt geänderte ist.

Filtern
-------

dupeGuru unterstützt das Filtern nach dem Scan. Damit können Sie Ihre Ergebnisse eingrenzen, um
Aktionen auf eine Teilmenge davon anzuwenden. Zum Beispiel könnten Sie mit dem Filter ganz einfach
alle Duplikate in Ihren Ergebnissen markieren, deren Dateiname "copy" enthält.

Um die Filterfunktion zu verwenden, geben Sie Ihren Filter in das Suchfeld "Filter" in der oberen
rechten Ecke des Ergebnisfensters ein. Was Sie in dieses Feld eingeben, wird auf den *gesamten Pfad*
jedes Duplikats in den Ergebnissen angewendet. Es werden nur Duplikat-*Gruppen* angezeigt, die
mindestens ein Duplikat enthalten, das dem Filter entspricht.

Bei Gruppen, in denen nicht alle Duplikate dem Filter entsprechen, zeigen wir trotzdem alle
Duplikate der Gruppe an. Nicht übereinstimmende Duplikate befinden sich jedoch im
"Referenzmodus". Daher können Sie Aktionen wie "Alles markieren" ausführen und sicher sein, dass
nur die gefilterten Duplikate markiert werden.

Um zum ungefilterten Ergebnis zurückzukehren, leeren Sie das Feld oder klicken Sie auf das "X".

Im einfachen Modus (dem Standardmodus) ist alles, was Sie als Filter eingeben, die Zeichenkette,
mit der tatsächlich gefiltert wird, mit Ausnahme eines Platzhalters: **\***. Wenn Sie also "[*]"
als Filter eingeben, passt er auf alles, was []-Klammern enthält, egal was zwischen diesen Klammern
steht.

Für fortgeschritteneres Filtern können Sie "Nutze reguläre Ausdrücke beim Filtern" einschalten.
Die Filterfunktion verwendet dann **reguläre Ausdrücke**. Ein regulärer Ausdruck ist eine Sprache
zum Abgleichen von Text. Sie zu erklären, würde den Rahmen dieses Dokuments sprengen. Ein guter
Ausgangspunkt, um sie zu lernen, ist `regular-expressions.info`_.

Die Groß-/Kleinschreibung wird sowohl im einfachen als auch im Regex-Modus nicht beachtet.

Damit der Filter passt, muss Ihr regulärer Ausdruck nicht den ganzen Dateinamen abdecken; der
Dateiname muss nur eine Zeichenkette enthalten, die dem Ausdruck entspricht.

Menü Datei
----------

**Exportiere als HTML...:**
    Nimmt die aktuellen Ergebnisse und erstellt daraus eine HTML-Datei. Die
    Spalten, die sichtbar sind, wenn Sie auf diese Schaltfläche klicken, sind die Spalten, die in der
    XHTML-Datei enthalten sind. Die Datei wird automatisch in Ihrem Standardbrowser geöffnet.

**Exportiere als CSV...:**
    Nimmt die aktuellen Ergebnisse und erstellt daraus eine CSV-Datei. Die
    Spalten, die sichtbar sind, wenn Sie auf diese Schaltfläche klicken, sind die Spalten, die in der
    XHTML-Datei enthalten sind. Die Datei wird automatisch in Ihrem Standardbrowser geöffnet.

Menü Aktionen
-------------

**Verschiebe Markierte in den Papierkorb...:**
    Verschiebt natürlich alle markierten Duplikate in den Papierkorb. Bevor es weitergeht,
    werden Ihnen die Lösch-Optionen angezeigt (siehe unten).
**Verschiebe Markierte nach...:**
    Fragt Sie nach einem Ziel und verschiebt dann alle markierten Dateien in dieses
    Ziel. Der Pfad der Quelldatei wird im Ziel möglicherweise nachgebildet, abhängig von der
    Einstellung "Kopieren und Verschieben".
**Kopiere Markierte nach...:**
    Fragt Sie nach einem Ziel und kopiert dann alle markierten Dateien in dieses
    Ziel. Der Pfad der Quelldatei wird im Ziel möglicherweise nachgebildet, abhängig von der
    Einstellung "Kopieren und Verschieben".
**Entferne Markierte aus den Ergebnissen:**
    Entfernt alle markierten Duplikate aus den Ergebnissen. Die tatsächlichen Dateien werden
    nicht angerührt und bleiben, wo sie sind.
**Entferne Auswahl aus den Ergebnissen:**
    Entfernt alle ausgewählten Duplikate aus den Ergebnissen. Beachten Sie, dass alle
    ausgewählten Referenzdateien ignoriert werden; mit dieser Aktion können nur Duplikate entfernt werden.
**Füge Auswahl der Ausnahmeliste hinzu:**
    Entfernt zuerst alle ausgewählten Duplikate aus den Ergebnissen und
    fügt dann die Übereinstimmung zwischen diesem Duplikat und der aktuellen Referenz der Ausnahmeliste
    hinzu. Diese Übereinstimmung wird bei weiteren Scans nicht mehr auftauchen. Das Duplikat selbst
    kann wieder auftauchen, aber mit einer anderen Referenzdatei. Sie können die Ausnahmeliste leeren,
    indem Sie sie über das Menü "Ansicht" anzeigen und dann die Schaltfläche "Liste leeren" verwenden.
**Mache Auswahl zur Referenz:**
    Macht alle ausgewählten Duplikate zur Referenz. Wenn ein Duplikat
    Teil einer Gruppe ist, deren Referenzdatei aus einem Referenzordner stammt (in blauer Farbe), wird
    für dieses Duplikat nichts unternommen. Wenn mehr als ein Duplikat derselben Gruppe
    ausgewählt ist, wird nur das erste jeder Gruppe zur Referenz gemacht.
**Öffne Auswahl mit Standard-Anwendung:**
    Öffnet die Datei mit der Anwendung, die dem Typ der ausgewählten Datei zugeordnet ist.
**Öffne den Über-Ordner der Auswahl:**
    Öffnet den Ordner, der die ausgewählte Datei enthält.
**Eigenen Befehl ausführen:**
    Ruft die externe Anwendung auf, die Sie in Ihren Einstellungen festgelegt haben, und übergibt
    die aktuelle Auswahl als Argumente. Wenn die Auswahl Referenzdateien enthält, für die **%d** und
    **%r** dieselbe Datei sind, fragt dupeGuru zuerst nach einer Bestätigung.
**Auswahl umbenennen:**
    Fragt Sie nach einem neuen Namen und benennt dann die ausgewählte Datei um.

Lösch-Optionen
--------------

Diese Optionen beeinflussen, wie das Löschen von Duplikaten erfolgt. Meistens müssen Sie keine
davon aktivieren.

**Verlinke gelöschte Dateien:**
    Die gelöschten Dateien werden durch einen Link auf die Referenzdatei ersetzt. Sie haben die Wahl,
    sie entweder durch einen `Symlink`_ oder einen `Hardlink`_ zu ersetzen. Es ist besser, die
    vollständigen Wikipedia-Seiten dazu zu lesen, um eine fundierte Entscheidung zu treffen, aber kurz
    gesagt ist ein Symlink eine Verknüpfung zum Pfad der Datei. Wird die Originaldatei gelöscht oder
    verschoben, ist der Link defekt. Ein Hardlink ist ein Link auf die Datei *selbst*. Dieser Link ist
    so gut wie eine "echte" Datei. Erst wenn *alle* Hardlinks auf eine Datei gelöscht sind, wird die
    Datei selbst gelöscht.

    Unter OSX und Linux wird diese Funktion vollständig unterstützt, unter Windows ist es dagegen
    etwas kompliziert. Windows XP unterstützt sie nicht, Vista und neuer dagegen schon. Damit die
    Funktion funktioniert, muss dupeGuru jedoch mit Administratorrechten ausgeführt werden.

**Ohne Papierkorb löschen:**
    Statt die Dateien in den Papierkorb zu verschieben, werden sie direkt gelöscht. Das dient
    der Fehlerbehebung, und normalerweise müssen Sie diese Option nicht aktivieren, es sei denn,
    dupeGuru hat Probleme, Dateien normal zu löschen, was vorkommen kann, wenn Sie versuchen, Dateien
    auf einem Netzwerkspeicher (NAS) zu löschen.

.. _regular-expressions.info: http://www.regular-expressions.info
.. _Hardlink: http://en.wikipedia.org/wiki/Hard_link
.. _Symlink: http://en.wikipedia.org/wiki/Symbolic_link
