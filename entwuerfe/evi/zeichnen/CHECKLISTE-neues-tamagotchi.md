# Checkliste: Neues Tamagotchi oder neues Merkmal zeichnen (Stand 30.11.2026)

Alles auf die 2048×2048-Vorlage (`vorlagen/`), transparent, nur Umrisse. Farben, Grautöne, Schatten und Füllung macht das Programm.
Dateiname: `<teil>-<name>.png` in den Ordner `<altersstufe>/<teil>/<ansicht>/` (Altersstufe bisher nur `erwachsen/`; Baby, Teenager, Oma später dasselbe nochmal).

**Gleich für alle (nicht neu zeichnen):** Kopf, Körper, Pfoten, Krause (immer weiß, nur Umriss genügt), Gesichter. Neu ist nur, was das Tamagotchi anders macht: Ohren, Schwanz, Muster, Zubehör.

## 1. Ohren (2 Dateien, `ohren/frontal/`)
- [ ] `ohr-<name>.png` aufrecht, beide Ohren in einer Datei
- [ ] `ohr-<name>-haengend.png` hängend (müde, traurig, krank, schlafend …)
- Nicht nötig: Seite, Rückansicht (Umriss wird automatisch gefüllt), Schnüffeln, Laufen (nehmen die Vorderansicht).
- Liegen die Ohren vor dem Kopf: `__vorne` an den Namen.

## 2. Schwanz (7 Haltungen)
| Haltung | Ordner / Datei | Wann im Spiel |
|---|---|---|
| sitzend | `schwaenze/frontal/schwanz-<name>.png` | normal, glücklich, staunen … |
| gesenkt | `schwaenze/frontal/schwanz-<name>-gesenkt.png` | müde, traurig, krank, schmutzig |
| laufen | `schwaenze/seite/schwanz-<name>-laufen.png` | gehen |
| liegend | `schwaenze/seite/schwanz-<name>-schlafend.png` | schlafen |
| hüpfen | `schwaenze/frontal/schwanz-<name>-huepfen.png` | hüpfen |
| von hinten | `schwaenze/hinten/schwanz-<name>.png` | Fenster |
| schnüffeln | `schwaenze/schnueffeln/schwanz-<name>.png` | Park |
- **Zustände desselben Schwanzes** (fleckig, gestreift …): jede Haltung braucht eine eigene Datei mit dem Muster, z. B. `schwanz-<name>-flecken-gesenkt.png`. Ohne Muster-Variante bleibt der Schwanz einfarbig.

## 3. Muster (frontal, `muster/frontal/`)
- [ ] `muster-<name>-koerper.png` (Flecken, Streifen … auf dem Körper)
- [ ] `muster-<name>-gesicht.png` (auf dem Kopf)
- Offen: Körpermuster gibt es bisher nur sitzend von vorn. In laufen, hüpfen, schlafend, Fenster und Schnüffeln erscheint es noch nicht.

## 4. Zubehör / Kopfschmuck (je Stück, frontal)
- [ ] `kopfschmuck/frontal/kopfschmuck-<name>.png` (Fühler, Schleife …), `halsschmuck/frontal/` (Halsband)
- [ ] Muster-Backen (z. B. Blitze) als Muster-Datei
- Soll es auch in anderen Haltungen sichtbar sein, braucht es diese Ansicht extra (`seite/`, `hinten/`, `schnueffeln/`).

## Reihenfolge im Bild (Endung im Dateinamen)
`__vorne` ganz nach vorn · `__hinten` ganz nach hinten · `__aufkoerper` direkt über dem Körper, unter Kopf und Krause.

## Mindestmenge pro neuem Tamagotchi
Ohren 2 + Schwanz 7 + Muster 2 = **11 Dateien** je Altersstufe. Jede Muster-Variante des Schwanzes: +7.
Kreuzungen brauchen **keine neuen Zeichnungen**: Sie mischen die vorhandenen Teile der Eltern. Nur ein neues Merkmal wird gezeichnet.

## Danach (für mich, nicht für dich)
Eintrag in `erwachsen/merkmale.json` ergänzen (Ohr, Schwanz, Krause, Gesichtsmuster) und `python3 software/schritt-10/tools/make-kreuzung.py` laufen lassen. Dann erben die Kinder die Merkmale im Spiel. Dateinamen wie oben (`ohr-<name>`, `schwanz-<name>…`, `krause-<name>`, `muster-<name>-gesicht`), dann findet das Programm alles von selbst.
