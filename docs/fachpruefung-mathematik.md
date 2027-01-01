# Fachprüfung: Mathematik-Beispiel

[`mathematik.json`](../examples/mathematik.json) enthält 22 eigenständig formulierte Übungsaufgaben mit eigenen Zahlen, Kontexten und Grafiken. Übernommen wurden nur Reihenfolge, Muster-IDs, Punkte und Planzeiten der Projektvorlage. Es wurden keine IBBW-Aufgaben rekonstruiert und keine Kinderdaten verwendet. [`mathematik-punkte.json`](../examples/mathematik-punkte.json) ist ein fiktives Beispiel mit der jeweils maximalen Punktzahl.

## Rechen- und Konstruktionsnachweise

| Nr. / Muster | Gegenprobe bzw. Konstruktion |
|---|---|
| 1 / M05 | 368 + 457 = 825; Gegenprobe: 825 − 457 = 368. 804 − 267 = 537; Gegenprobe: 537 + 267 = 804. |
| 2 / M03 | Die Bilder im Flur und Treppenhaus sind zwei getrennte Gruppen: 36 + 28 = 64. Probe: 64 − 28 = 36. |
| 3 / M06 | 6704 = 670 · 10 + 4. Die nächsten Vielfachen von 10 darüber und darunter sind 6710 und 6700. |
| 4 / M01 | 8 · 7 = 56; 4 · 24 = 96 ohne Rest; 9 · 8 = 72. |
| 5 / M07 | Die ersten vier Differenzen sind +20, −7, +20, −7. Weiter: 100 + 20 = 120; 120 − 7 = 113. |
| 6 / M08 | Nur A (8 + 8 + 8) und D (dreimal 8) zeigen drei Achtergruppen. B ergibt 11; C ergibt zwar 24, zeigt aber acht Dreiergruppen. Die Auswahlregel gibt für A und D allein 2 Punkte, für mehr richtige als falsche Buchstaben sonst 1, für gleich viele oder mehr falsche 0. |
| 7 / M09 | Für die untere Reihe `a, b, c` ist der Deckstein `(a + b) + (b + c) = 28 + b`. Die sechs Anordnungen ergeben die drei möglichen Spitzenwerte 32, 37 und 43. Nur `4, 15, 9` und `9, 15, 4` liefern 43. |
| 8 / M10 | 14 Zehner ergeben einen Hunderter und 4 Zehner. Probe ohne Umbündeln: 600 + 140 + 3 = 743. |
| 9 / M11 | 320 − 286 = 354 − 320 = 34. 510 − 490 = 530 − 510 = 20. Beide Zahlen haben gleiche Abstände zu den jeweiligen Randwerten. |
| 10 / M12 | 462 − 200 = 262. Da 200 um 3 größer als 197 ist, 3 wieder addieren: 265. Probe: 265 + 197 = 462. |
| 11 / M13 | A hat im 4 × 3-Rechteck eine rechteckige Aussparung `[1, 4] × [1, 3]`. B wird durch `(u, v) → (4 − v, 1 + u)` gedreht und verschoben und deckt die Aussparung genau ab: keine Lücke, keine Überlappung der Innenflächen. C hat ebenfalls 6 Flächeneinheiten, aber einen Treppenumriss, der unter keiner Vierteldrehung die rechteckige Lücke füllt. |
| 12 / M14 | Von unten nach oben: A hat 3 + 3 + 1 und B hat 4 + 2 + 1 Kästchen. Beide bedecken 7 gleich große Rasterzellen; unterschiedliche Umrisse ändern daran nichts. |
| 13 / M15 | Ohne Anzeigeversatz bildet `(x, y) → (2 − y, x)` die Vorlage auf B ab. A entsteht durch Spiegelung `(x, y) → (3 − x, y)` und stimmt mit keiner der vier auf denselben Ursprung verschobenen Drehstellungen überein. C stimmt ebenfalls mit keiner überein (ein Kästchen hat drei Nachbarn, in der Vorlage hat jedes höchstens zwei). |
| 14 / M16 | Ohne Anzeigeversatz bleiben die Ecken bei Spiegelung an `x = 4` und `y = 2` erhalten. Nur die obere und die untere Kante haben Länge 4. Eine Spiegelung muss deren Mittelpunkte entweder beide festhalten (senkrechte Achse) oder vertauschen (waagerechte Achse). Weitere Achsen sind daher ausgeschlossen. |
| 15 / M17 | `height_map` stimmt mit Bauplan und Würfelgrafik überein. Beim Blick von rechts werden die Stapel jeder Tiefenreihe auf dieselbe Senkrechte projiziert; nur die jeweils höchste belegte Stufe zählt. Von vorne nach hinten ergeben sich `max(1,0,1) = 1`, `max(3,1,0) = 3`, `max(1,2,1) = 2` und damit `right_view: [1, 3, 2]`. |
| 16 / M18 | Mit B `(1, 1)` entsteht das Netz `[(0,0),(1,0),(2,0),(3,0),(1,-1),(1,1)]`: Der Viererstreifen wird zum Mantel, die zwei gegenüberliegenden Laschen schließen Boden und Deckel. A `(2, −1)` erzeugt einen 2 × 2-Block; vier Würfelflächen können an keiner Ecke zusammentreffen. C `(4, 0)` verlängert den Mantel auf fünf Felder; das erste und fünfte Feld würden dieselbe Fläche belegen. `cube_net_valid` bestätigt A falsch, B richtig, C falsch. |
| 17 / M19 | In Cent: 2 · 135 = 270; 270 + 245 = 515; 1000 − 515 = 485. Probe: 515 + 485 = 1000. Das Rückgeld beträgt 4,85 €. |
| 18 / M20 | 14 Minuten bis 11:00 Uhr und weitere 14 bis 11:14 Uhr ergeben zusammen die geforderten 28 Minuten. |
| 19 / M21 | In einer Einheit verglichen: 18, 180 und 18 000 mm; 2, 200 und 20 000 ml. Nur 180 mm (18 cm) bzw. 200 ml liegen in der plausiblen Größenordnung für einen Esslöffel bzw. einen kleinen Trinkbecher. |
| 20 / M02 | 9 cm = 90 mm. 90 mm ist größer als 75 mm und 75 + 15 = 90. Also ist A um 15 mm länger. |
| 21 / M04 | Lila ist möglich, weil lila Felder vorkommen, aber wegen der gelben Felder nicht sicher. Gelb oder lila umfasst alle Felder und ist deshalb sicher. |
| 22 / M22 | In A gewinnen 2 von 5 Chips. In B entsprechen 10 Chips genau zwei solchen Fünfergruppen: 4 Sterne und 6 Kreise. Probe: 4/10 = 2/5. |

## Werkzeugprüfung und Grenzen

- Unabhängig nachgerechnet und konstruktiv geprüft; alle 22 Nummern, Muster-IDs, Punkte und Einzelzeiten stimmen mit `volltest-vorlagen.json` überein. Die Rubrikpunkte ergeben jeweils die Aufgabenpunkte. M13–M18 haben echte Grafiken im Werkzeugformat.
- `testwerkzeug.py validate` meldet 22 Aufgaben, 40 Punkte und 45 geplante Minuten. `score … --earned examples/mathematik-punkte.json` meldet 40/40 bzw. 100,0 % ohne offene Aufgaben. Beide Prüfungen liefen mit der Repo-CLI und zusätzlich mit der unveränderten Snapshot-CLI (0.3.1).
- Probe-Render mit der Repo-CLI: Aufgaben- und Lösungs-PDF mit je 5 Seiten; Textextraktion bestätigt die Vollständigkeit der Aufgabenblöcke und die Trennung von Aufgaben und Lösungen. Die Probeausgaben liegen außerhalb des Repos. Eine separate visuelle Druckprüfung ist damit nicht ersetzt.
- Die 45 Minuten sind eine Planung (40 Minuten Aufgaben + 5 Minuten Kontrolle), nicht mit Kindern gemessen. Die Übungspunkte sind kein amtliches Ergebnis und keine Grundlage für eine Schulartempfehlung.
