# Host-Prüfungen

| Prüfung | Status | Nachweis/Grenze |
| --- | --- | --- |
| Hermes: Skill-Erkennung | Bestanden | Installierter Windows-Hermes-Runtime. `skills.external_dirs` im isolierten Test-Datenordner über Hermes-Konfigurationssetter gesetzt und zurückgelesen; die echte `skill_view`-Funktion hat exakt den Arbeits-Skill und `references/originaltests.md` geladen. Das tägliche Profil blieb unverändert. |
| Windows: lokale Ausführung | Bestanden | Python 3.10 und 3.14; Punktbewertung, Geometrie, Quellenmodus und Fehlerverhalten im Projekt getestet. |
| Fehlendes ReportLab | Bestanden (CLI) | Start mit `python -S`: verständlicher Hinweis auf Textfassung, Exit 2, kein PDF, kein Scheindownload. |
| Deutsch / italienische Elternhilfe in frischer Hermes-Modellsitzung | Nicht ausgeführt | Sprachregeln stehen im geladenen Skill. Isolierter Test-Datenordner enthält keine Modellanmeldung; keine Kontodaten kopiert. |
| GitHub Actions / Linux | Nicht ausgeführt | Workflow lokal vorbereitet, kein Push. |
| ChatGPT-Installation / Scan / Publikation | Nicht ausgeführt | Separater Schritt aus einem freigegebenen GitHub-Tag. |
