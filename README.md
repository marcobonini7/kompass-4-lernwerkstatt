# Kompass 4 Lernwerkstatt

Eigene Übungen für Deutsch und Mathematik in Klasse 4 – gedacht für Eltern und andere Bezugspersonen. Die Lernwerkstatt ist keine amtliche Prüfung oder Empfehlung. Dieser lokale Prüfkandidat ist noch nicht zur Veröffentlichung freigegeben.

## Was der Skill anbietet

- Themenblätter und vollständige, eigene Testbeispiele: Mathematik 22, Deutsch 24 Aufgaben; je 40 eigene Übungspunkte und 45 geplante Minuten. Zeit und Schwierigkeit sind nicht empirisch kalibriert.
- Deutsche Kinderaufgaben und getrennte Lösungen; zusätzliche Erklärungen für Erwachsene auf Wunsch in einer anderen Sprache.
- Nachvollziehbare Teilpunkte und eine inoffizielle Auswertung. Offene Aufgaben sind nicht automatisch null; fehlerhafte Aufgaben lassen sich aus beiden Summen ausschließen.
- IBBW-Originale: Das portable Paket enthält **keine Original-PDFs**. Es nennt belegte Quellen. Wer ein rechtmäßig bezogenes, unverändertes PDF bereits besitzt, kann es lokal nach [Originalregister](skills/kompass-4-lernwerkstatt/assets/originale.json) ablegen. Das Werkzeug prüft die Prüfsumme und gibt es getrennt von eigenen Materialien aus.

## Lokal ausführen

Python 3.10 oder neuer; ReportLab wird für die PDF-Erstellung benötigt. Bei fehlender PDF-Laufzeit kann der Skill eine druckfreundliche Textfassung anbieten; das Kommando meldet den Grund und erzeugt keine Scheindateien.

Windows (PowerShell):

```powershell
py -3.10 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe skills/kompass-4-lernwerkstatt/scripts/testwerkzeug.py --help
```

Linux/macOS (Bash, Python ab 3.10):

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python skills/kompass-4-lernwerkstatt/scripts/testwerkzeug.py --help
```

Mit dem eingeschalteten Interpreter aus diesem Repository:

```bash
python skills/kompass-4-lernwerkstatt/scripts/testwerkzeug.py validate examples/deutsch.json
python skills/kompass-4-lernwerkstatt/scripts/testwerkzeug.py render examples/deutsch.json --outdir dist/pruefung
python skills/kompass-4-lernwerkstatt/scripts/testwerkzeug.py score examples/deutsch.json --earned examples/deutsch-punkte.json --exclude 2
python skills/kompass-4-lernwerkstatt/scripts/testwerkzeug.py original 2025 Deutsch --outdir dist/originale
```

## In Hermes nutzen

Den geprüften Ordner `skills` über `hermes config get skills.external_dirs --json` und `hermes config set skills.external_dirs '<vollständiges JSON-Array>'` einbinden: vorhandene Einträge behalten, absoluten Pfad zum entpackten `skills`-Ordner ergänzen. Eine frische Sitzung öffnen. Die Testumgebung bzw. das Profil muss den eingerichteten Python-Interpreter für PDF-Aufträge nutzen können. `hermes skills list --enabled-only` zeigt den Namen; den geladenen Pfad mit `skill_view` kontrollieren, falls ein gleichnamiger Skill installiert ist.

Beispiele:

- „Erstelle sechs Aufgaben zu Stellenwerten. Gib Aufgaben und Lösungen getrennt aus.“
- „Erstelle einen inoffiziellen Deutsch-Volltest mit eigenem Lesetext.“
- „Spiegami in italiano come aiutare un bambino; scrivi gli esercizi e le soluzioni per lui in tedesco.“

Keine Namen, Schulnoten, Fotos oder Schulunterlagen in einen Chat oder Fehlerbericht laden. Ein fremder KI-Dienst kann einen eigenen Tarif oder eigene Datenschutzbedingungen haben.

## Tests und Lizenzen

`python -m pip install -r requirements-test.txt` und `python -m pytest -q` aus dem Repo-Root. Der öffentliche Testlauf überspringt absichtlich sechs lokale Originaldateiprüfungen, wenn `KOMPASS_ORIGINALS_DIR` fehlt.

[Rechtehinweise des Prüfkandidaten](LICENSE.md) unterscheiden eigene Bestandteile, IBBW-Originale und Abhängigkeiten. Ziel für die Veröffentlichung: kostenlos und nichtkommerziell nutzbar und weiterentwickelbar. Dieser Kandidat erteilt keine neue Lizenz; Einreichung und Veröffentlichung sind gesonderte Schritte.
