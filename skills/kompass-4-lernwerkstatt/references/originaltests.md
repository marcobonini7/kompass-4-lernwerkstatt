# Originaltests ausgeben und aktualisieren

Die sechs Haupttermin-PDFs für Deutsch und Mathematik 2024 bis 2026 sind registriert, aber nicht Teil des portablen Release-Pakets. Für eine lokale Ausgabe jeweils die eigene rechtmäßig bezogene, unveränderte PDF unter dem registrierten Pfad in `../assets/originals/` ablegen. Dateipfade, Herausgeber, Quellen, Downloadquellen, Seitenzahlen, SHA-256 und Lizenznachweise stehen in [originale.json](../assets/originale.json). Die eigenständigen Begleitangaben liegen unter [Quellen und Lizenzen](../assets/originals/QUELLEN_UND_LIZENZEN.md).

## Verifiziertes Lizenzfundament

Für 2024 nennt eine archivierte offizielle IBBW-Veröffentlichungsseite vom 24. November 2025 ausdrücklich die Tests des Schuljahres 2024/2025, CC BY-NC-ND und den ausgeschriebenen Lizenznamen mit Version 4.0 International, gefolgt von den beiden Haupttermin-Links. Die damaligen Original-PDFs wurden aus archivierten offiziellen IBBW-Dateien unverändert übernommen; ihre Archivdigests wurden zusätzlich geprüft. Die heutigen früheren Live-PDF-URLs liefern inzwischen 404. Deshalb die funktionierenden Archivlinks im Register erhalten.

Für 2025 dokumentiert das Register den offiziellen Abruf und Lizenznachweis vom 25. November 2026. Der geprüfte Archivbeleg im Register verweist auf das Schuljahr 2025/26. Beide alten Live-PDF-Links lieferten bei der Prüfung am 1. Januar 2027 bereits die Hefte von 2026; für 2025 nur eine lokale PDF mit passendem SHA-256 als Original ausgeben. Für 2026 verlinkt die [IBBW-Konzeptionsseite](https://ibbw-bw.de/%2CLde_DE/Startseite/Pruefungen%2B_%2BLernstandserhebungen/Kompass%2B4-%2BKonzeption) beide Hefte des Schuljahres 2026/2027 und nennt CC BY-NC-ND mit Link auf Version 4.0.

Die Nachweise sind als reine Quell-/Lizenzmetadaten in [LIZENZNACHWEISE.json](../assets/originals/LIZENZNACHWEISE.json) dokumentiert. © IBBW in den Originalen erhalten. Keine unabhängige Freigabe unter der Projektlizenz behaupten.

## Ausgabe

Beispiel: `python3 scripts/testwerkzeug.py original 2026 Mathematik --outdir AUSGABE`.

Bei vorhandener Datei prüft das Werkzeug SHA-256, kopiert die Originalbytes und erstellt eine separate Quellen-/Lizenzdatei. Ohne Datei gibt es `source_only` mit Lizenz und Quellenkontext zurück. Nur `verified_download_url`, falls belegt, als Direktdownload nennen; kein Ersatz-PDF erzeugen. Die PDF nicht bearbeiten: keine eigenen Punkte, Lösungen, neuen Titelseiten, Wasserzeichen oder zusätzlichen Projektlogos einfügen. Zusätzliche Arbeitsblätter oder Korrekturhilfen getrennt erstellen und eindeutig als eigene, inoffizielle Materialien kennzeichnen.

Bei Ausgabe mindestens mitteilen: Titel/Jahr, „Herausgeber: Institut für Bildungsanalysen Baden-Württemberg (IBBW), © IBBW“, Quelle, „CC BY-NC-ND 4.0“, [Lizenzlink](https://creativecommons.org/licenses/by-nc-nd/4.0/) sowie „unverändert“. Die separate Lizenzdatei mit ausgeben oder ihre Angaben unmittelbar neben die PDF-Links setzen. Beide Quellenlinks bei 2024 sinnvoll erhalten: ursprüngliches IBBW und funktionsfähiges offizielles Archiv.

Nichtkommerzielles Weitergeben unveränderter Originale ist unter den Lizenzbedingungen erlaubt. Bearbeitete Fassungen dürfen unter dieser Lizenz nicht verbreitet werden. Lizenzhinweise nicht durch eine eigene Gesamtpaketlizenz überschreiben; keine amtliche Anerkennung suggerieren.

## Jahrgang 2026

Deckblätter: Deutsch 18.11.2026, Mathematik 19.11.2026. Die Dateinamen der IBBW-URLs enthalten weiterhin „2025_2026“, obwohl die PDFs zum Haupttermin 2026 gehören. Beide Hefte sind in der lokalen Übergabe unverändert enthalten. Siehe [Vergleich 2025/2026](vergleich-2025-2026.md) für eigene Übungstests.
