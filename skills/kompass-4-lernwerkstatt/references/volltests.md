# Vollständige Übungstests: 45 Minuten je Fach

## Ausgangspunkt und Grenzen

Die zwei Vorlagen in [volltest-vorlagen.json](volltest-vorlagen.json) beschreiben eigene vollständige Übungstests, orientiert an den Aufgabenformaten und am Umfang des Haupttermins 2025. Mathematik hat 22, Deutsch 24 nummerierte Aufgaben. Ein vollständiges Paket für beide Fächer besteht aus zwei getrennten 45-Minuten-Arbeiten; nicht beide Fächer in 45 Minuten pressen.

Jeder eigene Test hat standardmäßig 40 Übungspunkte. Die Verteilung ist eine eigene, offen dokumentierte Setzung und kein amtlicher Schlüssel. Die Zeitplanung ist heuristisch: Mathematik 40 Minuten Aufgaben plus 5 Minuten Kontrolle; Deutsch 5 Minuten Lesetext, 35 Minuten Aufgaben plus 5 Minuten Kontrolle. Ein einzelnes Kind kann länger benötigen. Nicht behaupten, die KI habe die tatsächliche Bearbeitungszeit oder amtliche Schwierigkeit empirisch nachgewiesen.

2025 bleibt die Standardvorlage; für Auswahl und Anspruch der neuen Aufgaben auch [2026 als zweite qualitative Referenz](vergleich-2025-2026.md) heranziehen. Das Kultusministerium dokumentiert für 2024 besonders in Mathematik ein zu hohes Niveau und zu knappe Zeit sowie die Überarbeitung für 2025. 2024 deshalb als historische Zusatz-/Knobelreferenz behandeln, nicht als Standard zum Hochziehen des Anspruchs. Die offizielle Information für 2025 beschreibt ungefähr 50 Prozent grundlegende, 25 Prozent mittlere und 25 Prozent erweiterte Aufgaben. Diese Mischung kann qualitativ helfen; eigene Schwierigkeitslabels sind keine amtlich ermittelten Niveaus und eine Aufgabenquote ist keine Punktequote.

Quellen: [KM: Rückblick 2024](https://km.baden-wuerttemberg.de/de/service/pressemitteilung/pid/zahlen-zu-kompass-4-zur-grundschulempfehlung-und-zum-unterrichtsausfall), [KM: Änderungen 2025](https://km.baden-wuerttemberg.de/fileadmin/redaktion/m-km/intern/PDF/Pressemitteilungen_Dokumente/2025/K4_Infopapier.pdf).

## Neue Tests erzeugen

1. Gewünschtes Fach bestimmen; ohne eindeutiges Fach kurz nachfragen. Die vollständige Fachvorlage lesen und alle Aufgabenbereiche berücksichtigen.
2. Eigenständige Texte, Kontexte, Zahlen und grafische Konstruktionen schreiben. Die Original-PDFs nur als unveränderte Referenzen verwenden. Keine Originalaufgabe durch bloßen Zahlentausch nachbauen.
3. Bei Deutsch einen eigenen Text von etwa 200–260 Wörtern in 4–5 Absätzen schreiben; einfache, klare Satzstruktur und überprüfbare Informationen verwenden. Feste Zeilen vor dem Layout festlegen. Für die sieben Leseaufgaben genügend Informationen, zwei echte Gründe und eine klare Ablaufbeschreibung einbauen.
4. Zu jeder Aufgabe zuerst Musterlösung und Bewertungskriterien schreiben. Teilaufgaben möglichst unabhängig lösbar halten. Eine verlangte Begründung extra bepunkten; bei mehreren gültigen Lösungen alle passenden Wege anerkennen.
5. Grafiken mathematisch konstruieren. Bei Würfelnetzen die Faltbarkeit und Antwortoptionen mit `cube_net_valid` aus dem Werkzeug prüfen. Bei Gebäudeansichten Höhenplan und Blickrichtung explizit festlegen. Bei Flächen und Drehungen mit Koordinaten arbeiten; keine ungeprüfte Bildgenerierung verwenden.
6. Aufgabentexte, Lösungen und Punktesummen unabhängig kontrollieren. Falsche Multiple-Choice-Optionen müssen tatsächlich falsch sein. Bei „alle passenden“ nicht jede richtige Markierung belohnen, wenn zugleich beliebig viele falsche markiert werden können: eine ausdrücklich dokumentierte, nichtnegative Auswahlregel festlegen.
7. Das JSON-Format unten nutzen, validieren und mit `scripts/testwerkzeug.py render` zwei getrennte PDFs sowie die Bewertungstabelle erstellen. PDF-Seiten rendern und exemplarisch visuell prüfen. Ohne passende Laufzeit die vollständig ausgearbeiteten Aufgaben und Lösungen druckfreundlich ausgeben; keinen nicht vorhandenen Download behaupten.

## Ergänzende Mathematikmuster

Die Grundmuster M01–M04 stehen in [mathematik.md](mathematik.md). Die neuen Familien:

- M05 Addition/Subtraktion: zwei Rechnungen, Überträge passend wählen; Probe durch Umkehroperation. Beispiel 1426 + 357 = 1783.
- M06 Nachbarzehner: nicht durch 10 teilbare Zahl wählen, z. B. 5837 zwischen 5830 und 5840; nicht irrtümlich Nachbarhunderter bilden.
- M07 Wechselregel: mindestens zwei vollständige Wiederholungen einer Regel vorgeben, z. B. +40, −15; beide Schritte und Reihenfolge prüfen.
- M08 Multiplikationsdarstellungen: Gruppenanzahl und Gruppengröße klar benennen. Gleiches Ergebnis ist nicht automatisch dieselbe dargestellte Situation; Aufgabenauftrag entsprechend formulieren.
- M09 Dreistöckige Zahlenmauer: jeder Stein ist die Summe der zwei darunter; Deckstein a + 2b + c. Bei größtem Deckstein die größte Grundzahl in die Mitte legen. Spiegelverkehrte Anordnungen beide zulassen.
- M10 Stellenwerte: Bündeln erklären, z. B. 4 Hunderter, 12 Zehner, 7 Einer = 527. Bei ungebündelten Darstellungen die zusätzlichen Zehner nicht ignorieren.
- M11 Mitte: zwei ganze Randwerte mit gerader Differenz, Mitte = kleinerer Wert + halbe Differenz; nicht allein letzten Ziffern mitteln.
- M12 Ausgleich: beim Subtrahieren von n−k zunächst n abziehen und k wieder hinzufügen. Beispiel 623−98 = 623−100+2 = 525.
- M13 Zusammensetzen: selbst konstruierte Polygonteile so wählen, dass eine durch Translation/Drehung überprüfte lückenlose Rechteckzerlegung entsteht. Fläche allein genügt nicht als Beweis der Passform.
- M14 Gleiche Flächen: gleich große Rasterzellen zählen oder Figuren zerlegen. Unterschiedlicher Umriss und unterschiedliche Orientierung können denselben Inhalt haben; Umfang nicht verwechseln.
- M15 Drehung: Polygone exakt um 90/180/270 Grad transformieren und verschieben. Spiegelbilder als Ablenker nur bei unsymmetrischer Ausgangsfigur verwenden.
- M16 Symmetrie: z. B. ein nichtquadratisches Rechteck mit zwei Achsen oder ein Quadrat mit vier. Alle Achsen prüfen, keine Rotationssymmetrie als Spiegelachse werten.
- M17 Gebäudeansicht: Höhenplan mit höchstens 3×3 Feldern und Höhen 0–3; für rechte Ansicht pro Tiefenreihe das Maximum über die Spalten. Leserichtung der Antwortdarstellung beschriften und verdeckte Würfel berücksichtigen.
- M18 Würfelnetz: aus gültigem Sechsernetz eine Fläche entfernen; mögliche Ergänzungen nach Faltprüfung bewerten. Mehrere gültige Ergänzungen akzeptieren, sofern nicht genau eine aus geprüften Auswahlmöglichkeiten verlangt wird.
- M19 Geld: klare Preistafel, Stückpreise und Mengen; bei Rückgeld ausreichenden Zahlbetrag. Rechenweg in Cent prüfen, Dezimalkommas korrekt darstellen.
- M20 Zeit: Uhrzeit plus Zeitspanne mit 60er-Übergang, z. B. 14:38 + 35 Minuten = 15:13. Tageswechsel nur ausdrücklich einsetzen.
- M21 Größen schätzen: alltagsnahe Größen mit deutlich unterscheidbaren Optionen, z. B. Radiergummilänge ungefähr 4 cm; Schätzwerte nicht als exakte Naturkonstanten behaupten.
- M22 Gleiche Gewinnchance: einfache gleichwertige Anteile, z. B. 1 von 3 und 2 von 6. Beschriftete Kugelzahlen nutzen; bei freier Färbung jede passende Lösung akzeptieren. Kleine Mengen, Bruchrechnung nicht als vorausgesetzte Lösungsform verlangen.

## Ergänzende Deutschmuster

D01–D04 stehen in [deutsch.md](deutsch.md). Zusätzliche Familien:

- D05 Wortfamilie/Schreibweise: häufige eigene Wörter, etwa er isst / wir essen; lange und kurze Vokale und Wortfamilie korrekt erklären. Pro Lücke passende Buchstabenanzahl nennen.
- D06 Großschreibung: Satzanfang und Nomen, keine versehentlich mehrdeutigen substantivierten Wörter im Grundlagenauftrag. Pro vorher festgelegter Entscheidung Teilpunkte.
- D07 Fehler finden: genau die angekündigte Zahl eindeutiger Fehler einbauen; grammatisch richtige Restfassung prüfen. Jedes richtig korrigierte Zielwort unabhängig bewerten.
- D08 Wörtliche Rede: vollständigen Begleitsatz und eindeutige Reihenfolge vorgeben; Satzzeichen nach deutscher Konvention. Vier angekündigte Zielzeichen à 0,5 Punkte sind eine mögliche eigene 2-Punkte-Regel.
- D09 Wortgrenzen: eine eindeutig segmentierbare Zeichenkette zu einem ganzen Satz; Wortgrenzen und Schreibung getrennt prüfen.
- D10 Zusammengesetzte Nomen: eigene alltagssprachlich gebräuchliche Komposita; Fugenelemente beachten und gültige Alternativen anerkennen. Beispiel Tasche für den Sport → Sporttasche.
- D11 Verb/Grundform: Verb im Satz identifizieren und passenden Infinitiv bilden; trennbare Verben nur gezielt.
- D12 Wortstamm: zunächst eindeutige Familien ohne Stammvokalwechsel, z. B. spielen, Spieler, verspielt. Bei Stammwechseln verschiedene Formen begründen statt künstlich identische Buchstaben zu verlangen.
- D13 Adjektivbeugung: zwei klare Lücken, Artikel, Numerus und Kasus berücksichtigen, z. B. der warme Tee / die bunten Bilder.
- D14 Steigerung: vergleichbare häufige Adjektive; zwei Formen à 0,5 Punkte. Beispiel jung, jünger, am jüngsten. Nicht steigerbare Adjektive nur in einer ausdrücklich passenden Zusatzaufgabe.
- D15 Zeitformen: Präsens, Präteritum und Perfekt anhand der Verbformen zuordnen. Ein Zeitadverb allein bestimmt die grammatische Zeitform nicht.
- D16 Bestimmungswort/Wortart: das erste Element eines Kompositums in seine Grundform bringen, z. B. Leselampe → lesen, Verb. Nicht die Wortart des ganzen Nomens als Antwort für das Bestimmungswort verwenden.
- D17 Verbformen: Person und Numerus explizit vorgeben; häufige starke Verben wie fahren, lesen oder gehen prüfen. Bei zwei vorgegebenen Präsensformen je Grundform und Präteritum ergänzen lassen: vier Felder à 0,5 Punkte.
- D18 Kongruenz: passende Subjekt-Prädikat-Verbindungen mit eindeutiger Person/Zahl; alle grammatisch richtigen Verbindungen zulassen.
- D04 Satzglieder im Volltest: für den vorgesehenen 1 Punkt zwei ausdrücklich verlangte Zielgruppen à 0,5 bewerten; weitere Gruppen dürfen als freiwillige, nicht zusätzlich bewertete Übung hinzukommen. Keine versteckten Doppelanforderungen ohne Punkte.

## Datenformat und Befehle

Ein JSON-Objekt mit `subject` (Deutsch/Mathematik), `duration_minutes: 45`, `reference_year: 2025`, `reading_minutes`, `review_minutes`, optional `reading_lines` (bei Deutsch erforderlich), und `tasks` schreiben. Für jede Aufgabe: `id`, `pattern`, `points`, `minutes`, `prompt`, `solution`, `rubric` (Liste mit `criterion` und `points`), optional `answer_lines` und `figure`. Figurenformat siehe Werkzeug-Quelltext: `polygons`, `grid`, `net`, `cubes`. Lösungen und Rubrik gehören ausschließlich auf das Elternblatt.

`python3 scripts/testwerkzeug.py validate test.json`

`python3 scripts/testwerkzeug.py render test.json --outdir ausgabe`

`python3 scripts/testwerkzeug.py score test.json --earned erreichte_punkte.json`

Für `--earned` eine JSON-Zuordnung der Aufgabennummern zu erreichten Punkten verwenden, z. B. `{"1": 2, "2": 1}`; fehlende Aufgaben nur nach Abschluss ausdrücklich mit `--missing-zero` als 0 werten, sonst als noch offen ausweisen. Fehlerhafte Aufgaben einzeln mit `--exclude NUMMER` aus Zähler und Nenner herausnehmen; die unveränderte Vorlage behält 40 Punkte.

Prozent = erreichte Punkte / erreichbare Punkte × 100. Bei 30 von 40 Punkten sind das 75 Prozent. Keine Prozentzahl der richtig gelösten Hauptaufgaben verwenden. Bei zwei Fachtests die Prozente je Fach und auf Wunsch ihr arithmetisches Mittel ausweisen; dieses von einer nach Punktmaxima gewichteten Gesamtquote unterscheiden. Aus eigenen Tests keine amtliche Schulartempfehlung ableiten.

## Qualitativer Abgleich mit 2026

Vor dem Schreiben jedes Volltests den [Vergleich 2025/2026](vergleich-2025-2026.md) auf das Fach anwenden. Die feste 2025-Fachvorlage und ihre 40 Übungspunkte bleiben vergleichbar. Die 2026-Hefte dienen zur Auswahl eigener Kontexte, zur Mischung von kurzen und mehrschrittigen Aufgaben und zur Plausibilitätsprüfung des Zeitbudgets. Keine amtliche oder empirische Gleichwertigkeit behaupten.
