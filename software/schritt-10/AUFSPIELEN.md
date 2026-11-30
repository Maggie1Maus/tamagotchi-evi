# Aufspielen auf das Tamagotchi (Waveshare RP2350)

Stand: 30. November 2026 (Evi mit neuen Ohren, Thermometer, Schmutzflecken, Rückansicht, Schnüffeln, Hüpfen, Laufen müde).

1. **Aktuellen Stand holen:** im Projektordner `git pull` (alles liegt auf `main`).
2. **Sketch öffnen:** Arduino IDE → `software/schritt-10/evi-handy/evi-handy.ino` (der ganze Ordner `evi-handy` muss daneben liegen; `pausiert-garten/` bleibt unbenutzt).
3. **Board:** „Raspberry Pi Pico 2“ (Paket arduino-pico 6.4.0), wie bei den letzten Aufspielen. Einstellungen unverändert lassen (Flash 16 MB).
4. **Hochladen:** Beim ersten Mal nach dem Ausstecken BOOT-Taste halten und USB einstecken, dann „Hochladen“. Mit AAA-Batterien bleibt `BAT_HALTEN = false` in `board.h` (erst mit Akku auf `true`).
5. **Ansehen:** laufen (die ersten 6 Sekunden fröhlich, dann müde), krank mit Thermometer, schmutzig mit Flecken, Fenster (Rückansicht), schlafend (Ohren vor dem Körper), hüpfen, Park: Schnüffeln, die neuen buschigen Ohren in jedem Bild.

Auf dem PC geprüft (alle Prüfprogramme in `tools/pc-nachbildung/pruefen.sh`); die echte Pico-Übersetzung und das Aussehen auf dem Display sind **noch nicht** getestet. Hinweis: Das Spielstand-Format hat sich nicht geändert, der Spielstand bleibt erhalten.
