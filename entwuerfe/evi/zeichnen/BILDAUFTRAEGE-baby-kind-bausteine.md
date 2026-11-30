# Bildaufträge für die Bausteine von Baby und Kind (Evi)

Stand: 30. November 2026. Nur Evi, noch keine anderen Tamagotchis. „Kind“ = **Teenager** (so heißt die Stufe im Projekt). Oma/Senior steht nicht drin; sag Bescheid, dann schreibe ich sie nach demselben Muster.

Ziel: Jeder Baustein kommt **einzeln**, an **derselben Stelle** auf einer **quadratischen Leinwand**, nur schwarze Umrisse auf Weiß. Füllung, Graustufen und Schatten macht das Programm (siehe `CHECKLISTE-neues-tamagotchi.md`). Ordner und Dateinamen unten entsprechen dem Erwachsenen-Aufbau, nur unter `baby/` bzw. `teenager/`.

## So gehst du vor

0. **Die Bild-KI hat Zugang zum Repo.** Du lädst also nichts hoch: Jeder Prompt nennt die Dateien mit ihrem Repo-Pfad (`entwuerfe/evi/…`), die KI liest sie selbst und speichert das Ergebnis unter dem genannten Pfad.
1. **`<STUFE>` ersetzen:** In jedem Prompt steht `<STUFE>` für `baby` oder `teenager`. Vor dem Abschicken durch die Stufe ersetzen (Suchen & Ersetzen im Text genügt).
2. **Referenz (Image 1)** steht im Altersblock unten: Baby `entwuerfe/evi/zeichnen/baby/vorlagen/evi-baby-gluecklich-graustufen.png`, Kind `entwuerfe/evi/zeichnen/teenager/vorlagen/evi-teenager-gluecklich-graustufen.png`. Evi wird nur auseinandergenommen, nicht neu gezeichnet.
3. **Pro Anfrage genau ein Baustein.** Prompt = *Gemeinsamer Anfang* + *Altersblock* + *Satz des Bausteins*.
4. **Reihenfolge einhalten:** erst **Kopf (leer)** und **Körper**, dann alles andere. Gesichter, Ohren und Krause nehmen den fertigen leeren Kopf aus dem Repo als zweites Bild (Pfad steht dabei).
5. **Prüfen:** Liegt der Baustein an der Stelle wie in der Referenz? Kleine Verschiebungen richte ich am PC aus.

Tipp: Pro Baustein 2–3 Versuche erzeugen und den nehmen, der am genauesten der Referenz entspricht.

---

## Gemeinsamer Anfang (immer vorn dran)

```
Use case: precise-object-edit / part extraction for a modular pixel-art character kit. Input image 1 (given by repo path below): the exact approved EVI drawing of this age stage (identity, proportions and pixel grid reference). Produce ONE single image that contains ONLY the requested part of this character, drawn EXACTLY as in the reference: same pixel grid, same outline thickness, same size, and at EXACTLY the same position and scale on the canvas as in the reference, so the output can be laid over the reference and match pixel for pixel. Do NOT redraw, restyle, redesign or "improve" anything; copy the part 1:1. Everything that is not the requested part must be completely removed. Where the part is partly hidden behind another part in the reference, complete it plausibly behind it with the same outline style, and let it reach slightly (a few pixels) into neighbouring parts so there will be no gap later. The reference is a GREYSCALE picture: ignore its grey fills and shading and copy only its outlines and details. Output style: crisp stepped low-resolution PIXEL-ART outlines in solid BLACK on a flat pure WHITE background, closed outlines wherever the part is a filled shape (so it can be filled later), BLACK AND WHITE ONLY, no gray, no colour, no gradients, no shading, no anti-aliasing, no smooth vector lines. Square canvas, same canvas as the reference. No caption, no text, no scenery, no floor, no shadow, no UI, no watermark, no other parts, no other characters.
```

## Altersblock – hinten anfügen (nur einen davon)

**Baby:**
```
Image 1 (read it from the repo): entwuerfe/evi/zeichnen/baby/vorlagen/evi-baby-gluecklich-graustufen.png. AGE LOCK: Infant Evi exactly as in image 1: oversized ROUND head, short broad rounded-triangular ears pointing outward, one tiny forehead tuft, very tiny round squat body, short front legs and little paws, small three-lobed white collar, SHORT chubby tail with white tip on the viewer's right. Do not grow her into a teenager or adult.
```

**Kind (Teenager):**
```
Image 1 (read it from the repo): entwuerfe/evi/zeichnen/teenager/vorlagen/evi-teenager-gluecklich-graustufen.png. AGE LOCK: Teenage Evi exactly as in image 1: taller slim juvenile body, distinctly longer front legs, large head, long lively pointed ears, three small forehead spikes, partially grown white ruff and medium-sized bushy tail on the viewer's right. Preserve these teenage proportions rather than adult or infant proportions.
```

---

## Liste der Bausteine (je Altersstufe 40 Stück)

Übersicht, damit du abhaken kannst. **Pfad** = unter `baby/` bzw. `teenager/` in `entwuerfe/evi/zeichnen/`.

| Nr. | Baustein | Datei (Pfad) | Wofür |
|---|---|---|---|
| 1 | leerer Kopf | `koepfe/frontal/kopf-rund.png` | Grundlage aller Gesichter |
| 2–3 | Ohren aufrecht / hängend | `ohren/frontal/ohr-buschel.png`, `ohr-buschel-haengend.png` | alle Gefühle |
| 4 | Krause | `halsschmuck/frontal/krause-evi.png` | immer weiß |
| 5 | Krause von hinten | `halsschmuck/hinten/krause-evi.png` | Fenster |
| 6 | Krause beim Schnüffeln | `halsschmuck/schnueffeln/krause-evi.png` | Park |
| 7–9 | Körper sitzend (3 Varianten) | `koerper/frontal/koerper-sitzend.png`, `-ohne-pfote-links`, `-ohne-vorderpfoten` | Standard, hungrig/denken/gähnen, beleidigt/Garten |
| 10 | Körper hüpfen | `koerper/frontal/koerper-huepfen.png` | hüpfen |
| 11 | Körper laufen | `koerper/seite/koerper-laufen.png` | laufen |
| 12 | Körper schlafend | `koerper/seite/koerper-schlafend.png` | schlafen |
| 13 | Körper von hinten | `koerper/hinten/koerper-sitzend.png` | Fenster |
| 14 | Körper schnüffeln (mit Kopf und Gesicht) | `koerper/schnueffeln/koerper-schnueffeln.png` | Park |
| 15–21 | Schwanz in 7 Haltungen | siehe unten | alle |
| 22–25 | Pfoten (4 Stück) | `pfoten/frontal/…` | Gesten |
| 26–37 | Gesichter (12 Stück) | `gesichter/frontal/gesicht-….png` | Gefühle |
| 38 | Thermometer | `zubehoer/frontal/thermometer.png` | krank |
| 39 | Schmutzflecken | `muster/frontal/muster-schmutz-koerper.png` | schmutzig |
| 40 | Fellpunkte (Sprenkel) | `muster/frontal/muster-sprenkel.png` | optional |

---

## 1. Kopf (leer)

`koepfe/frontal/kopf-rund.png`
```
Save the result as: entwuerfe/evi/zeichnen/<STUFE>/koepfe/frontal/kopf-rund.png
Requested part: the HEAD only, seen from the front: the rounded head shape with its forehead tuft(s) and the cheek outline, but WITHOUT ears, WITHOUT any face (no eyes, no nose, no mouth, no cheek marks, no fur dots), WITHOUT the white collar/ruff and without body. The head is an empty closed outline shape, at exactly the position it has in the reference. Where the ears and the collar overlapped the head, close the head outline cleanly behind them.
```

## 2–3. Ohren

`ohren/frontal/ohr-buschel.png` (aufrecht)
```
Save the result as: entwuerfe/evi/zeichnen/<STUFE>/ohren/frontal/ohr-buschel.png
Requested part: BOTH EARS only, upright, exactly as in the reference, both in the same image at their exact positions (left ear and right ear, each with its black inner ear area and its fur dots), without head, face, collar, body or tail. Close the outline at the bottom of each ear where it disappears behind the head, reaching a few pixels into where the head would be.
```

`ohren/frontal/ohr-buschel-haengend.png` (hängend)
```
Save the result as: entwuerfe/evi/zeichnen/<STUFE>/ohren/frontal/ohr-buschel-haengend.png
Requested part: BOTH EARS only, but DROOPING: the same two ears (same size, same shape, same black inner area, same fur dots) bent over and hanging down and outward at the sides of where the head is, as for a tired or sad animal. Both ears in one image, mirror-symmetric, attached at the same base points as the upright ears in the reference. No head, face, collar, body or tail.
```

## 4–6. Krause

`halsschmuck/frontal/krause-evi.png`
```
Save the result as: entwuerfe/evi/zeichnen/<STUFE>/halsschmuck/frontal/krause-evi.png
Requested part: the WHITE COLLAR / RUFF only (the fluffy neck ruff with its rounded hanging tufts), seen from the front, exactly where it is in the reference, drawn as a closed outline shape, without head, ears, body, legs, tail or face.
```

`halsschmuck/hinten/krause-evi.png`
```
Save the result as: entwuerfe/evi/zeichnen/<STUFE>/halsschmuck/hinten/krause-evi.png
Requested part: the WHITE COLLAR / RUFF only, seen from BEHIND, as it would appear around the neck of the same animal seen from the back: the same fluffy ruff shape, same tuft sizes, same position as the collar in the reference. Closed outline shape only, without head, ears, body, legs or tail.
```

`halsschmuck/schnueffeln/krause-evi.png`
```
Save the result as: entwuerfe/evi/zeichnen/<STUFE>/halsschmuck/schnueffeln/krause-evi.png
Requested part: the WHITE COLLAR / RUFF only, for a pose in which the animal bends forward with the head low, sniffing the ground: the same fluffy ruff seen from the front but sitting lower and tilted forward, hanging out at both sides of the lowered head. Closed outline shape only, without head, ears, body, legs or tail.
```

## 7–9. Körper sitzend (3 Varianten)

`koerper/frontal/koerper-sitzend.png`
```
Save the result as: entwuerfe/evi/zeichnen/<STUFE>/koerper/frontal/koerper-sitzend.png
Requested part: the BODY only, seated, front view: torso, belly, both front legs and both little front paws, both hind feet visible at the bottom, exactly as in the reference with its fur dots. WITHOUT head, ears, collar, face and tail. Where the head and collar overlapped the body, complete the upper body outline cleanly behind them. Closed outline shape.
```

`koerper/frontal/koerper-sitzend-ohne-pfote-links.png`
```
Save the result as: entwuerfe/evi/zeichnen/<STUFE>/koerper/frontal/koerper-sitzend-ohne-pfote-links.png
Requested part: the same seated BODY as in the reference (no head, no ears, no collar, no face, no tail), but WITHOUT the front paw / front leg on the viewer's LEFT: that arm is simply missing, the body outline is closed cleanly where the arm would be, so a separate raised paw can be added later. The other front paw and both hind feet stay exactly as in the reference.
```

`koerper/frontal/koerper-sitzend-ohne-vorderpfoten.png`
```
Save the result as: entwuerfe/evi/zeichnen/<STUFE>/koerper/frontal/koerper-sitzend-ohne-vorderpfoten.png
Requested part: the same seated BODY as in the reference (no head, no ears, no collar, no face, no tail), but WITHOUT BOTH FRONT LEGS and front paws: only the torso/belly and the hind feet remain, the body outline is closed cleanly where the arms would be, so separate arms can be added later.
```

## 10–14. Körper in anderen Haltungen

Hier muss die KI die **Haltung** ändern. Das ist neu gezeichnet; dafür dient als zweites Referenzbild die **Erwachsenen-Version** (zur Orientierung, nur die Haltung), die Proportionen kommen von Baby bzw. Kind.

`koerper/frontal/koerper-huepfen.png` – zweites Bild (im Repo): `entwuerfe/evi/zeichnen/erwachsen/koerper/frontal/koerper-huepfen.png`
```
Save the result as: entwuerfe/evi/zeichnen/<STUFE>/koerper/frontal/koerper-huepfen.png
Image 2 (read it from the repo): entwuerfe/evi/zeichnen/erwachsen/koerper/frontal/koerper-huepfen.png
Requested part: the BODY only, in a JUMPING pose seen from the front: the same body as in image 1 (same proportions, same fur dots) but in mid-air with all four paws lifted off the ground and spread slightly, the front legs stretched up and out in joy, hind legs tucked. Image 2 shows ONLY the pose idea for this (an adult version); keep the age proportions of image 1. WITHOUT head, ears, collar, face and tail. Leave a clean closed outline at the neck. Keep the body at the same horizontal position and about the same size as in image 1.
```

`koerper/seite/koerper-laufen.png` – zweites Bild (im Repo): `entwuerfe/evi/zeichnen/erwachsen/koerper/seite/koerper-laufen.png`
```
Save the result as: entwuerfe/evi/zeichnen/<STUFE>/koerper/seite/koerper-laufen.png
Image 2 (read it from the repo): entwuerfe/evi/zeichnen/erwachsen/koerper/seite/koerper-laufen.png
Requested part: the BODY only, WALKING toward the viewer's LEFT in a side view, mid-step: one front paw lifted forward, the opposite hind paw pushing off. Same proportions, outline style and fur dots as the body in image 1. Image 2 shows ONLY the pose idea (an adult version); keep the age proportions of image 1. WITHOUT head, ears, collar, face and tail; the neck opening on the viewer's left side is closed with a clean outline. The feet stand on the same ground line as in image 1.
```

`koerper/seite/koerper-schlafend.png` – zweites Bild (im Repo): `entwuerfe/evi/zeichnen/erwachsen/koerper/seite/koerper-schlafend.png`
```
Save the result as: entwuerfe/evi/zeichnen/<STUFE>/koerper/seite/koerper-schlafend.png
Image 2 (read it from the repo): entwuerfe/evi/zeichnen/erwachsen/koerper/seite/koerper-schlafend.png
Requested part: the BODY only, LYING DOWN asleep in a curled resting pose, seen from the side/three-quarter, front paws tucked forward under where the head would rest. Same proportions, outline style and fur dots as the body in image 1. Image 2 shows ONLY the pose idea (an adult version); keep the age proportions of image 1. WITHOUT head, ears, collar, face and tail. Clean closed outline where the head would attach.
```

`koerper/hinten/koerper-sitzend.png` – zweites Bild (im Repo): `entwuerfe/evi/zeichnen/erwachsen/koerper/hinten/koerper-sitzend.png`
```
Save the result as: entwuerfe/evi/zeichnen/<STUFE>/koerper/hinten/koerper-sitzend.png
Image 2 (read it from the repo): entwuerfe/evi/zeichnen/erwachsen/koerper/hinten/koerper-sitzend.png
Requested part: the BODY only, seated and seen from BEHIND: rounded back with fur dots, both hind feet visible at the bottom, the arms barely visible at the sides. Same proportions and outline style as the body in image 1. Image 2 shows ONLY the pose idea (an adult version); keep the age proportions of image 1. WITHOUT head, ears, collar and tail. Clean closed outline at the neck.
```

`koerper/schnueffeln/koerper-schnueffeln.png` – zweites Bild (im Repo): `entwuerfe/evi/zeichnen/erwachsen/koerper/schnueffeln/koerper-schnueffeln.png`
```
Save the result as: entwuerfe/evi/zeichnen/<STUFE>/koerper/schnueffeln/koerper-schnueffeln.png
Image 2 (read it from the repo): entwuerfe/evi/zeichnen/erwachsen/koerper/schnueffeln/koerper-schnueffeln.png
Requested part: the BODY WITH THE HEAD AND FACE (this one is one single piece) in a SNIFFING pose seen from the front: the animal bends forward, head low near the ground with the nose pointing down and eyes looking down, rear end a bit higher, front paws on the ground. Same proportions, outline style and fur dots as image 1. Image 2 shows ONLY the pose idea (an adult version); keep the age proportions of image 1, including the baby's/teenager's head size. WITHOUT ears, collar and tail (those are separate parts).
```

## 15–21. Schwanz (7 Haltungen)

Gemeinsamer Satz für alle sieben (nur `<POSE>` und den Speicherpfad aus der Tabelle austauschen; `<STUFE>` = `baby` oder `teenager`). Die Pfade in der Tabelle gelten unter `entwuerfe/evi/zeichnen/<STUFE>/`:

```
Requested part: the TAIL only (bushy tail with its white tip and fur dots, as in the reference, same size and outline style), without any body, head or ears. Draw it so that its base reaches a few pixels into where the body would be. Pose: <POSE>
Save the result as: entwuerfe/evi/zeichnen/<STUFE>/<Pfad aus der Tabelle>
```

| Datei | `<POSE>` |
|---|---|
| `schwaenze/frontal/schwanz-buschel.png` | exactly as in the reference: seated, tail curling up on the viewer's right, tip lifted. |
| `schwaenze/frontal/schwanz-buschel-gesenkt.png` | LOWERED: the same tail resting low and drooping toward the ground on the viewer's right, tip near the floor, for a tired or sad animal. |
| `schwaenze/frontal/schwanz-buschel-huepfen.png` | FLUNG UP: the same tail swung up and outward on the viewer's right, as when jumping for joy. |
| `schwaenze/seite/schwanz-buschel-laufen.png` | SIDE VIEW, walking toward the viewer's LEFT: the tail trails behind on the viewer's RIGHT, slightly raised, base on the left end of the tail. |
| `schwaenze/seite/schwanz-buschel-schlafend.png` | LYING asleep: the same tail curled and lying flat on the ground, curving around the sleeping body, white tip visible. |
| `schwaenze/hinten/schwanz-buschel.png` | seen from BEHIND: the tail lies in front of the body, curled on the floor toward the viewer's right, white tip visible. |
| `schwaenze/schnueffeln/schwanz-buschel.png` | SNIFFING pose: the tail is raised and held up and out behind the raised rear end, slightly curled. |

## 22–25. Pfoten (einzelne Gesten)

Jeweils **nur die Pfote bzw. die Arme**, an der Stelle, an der sie im fertigen Bild sitzen. Zweites Bild: die Erwachsenen-Datei als Orientierung für Haltung und Lage.

`pfoten/frontal/pfote-finger.png` – zweites Bild (im Repo): `entwuerfe/evi/zeichnen/erwachsen/pfoten/frontal/pfote-finger.png`
```
Save the result as: entwuerfe/evi/zeichnen/<STUFE>/pfoten/frontal/pfote-finger.png
Image 2 (read it from the repo): entwuerfe/evi/zeichnen/erwachsen/pfoten/frontal/pfote-finger.png
Requested part: ONE small front paw (the animal's left arm, on the viewer's left) raised in front of the chest with a single finger/toe pointing up to the chin, as when thinking or asking. Only this paw and its forearm, same age proportions as image 1 (small chubby for a baby / longer and slimmer for a teenager). Image 2 shows only the idea of the gesture and its position (an adult version).
```

`pfoten/frontal/pfote-gesicht.png` – zweites Bild (im Repo): `entwuerfe/evi/zeichnen/erwachsen/pfoten/frontal/pfote-gesicht.png`
```
Save the result as: entwuerfe/evi/zeichnen/<STUFE>/pfoten/frontal/pfote-gesicht.png
Image 2 (read it from the repo): entwuerfe/evi/zeichnen/erwachsen/pfoten/frontal/pfote-gesicht.png
Requested part: ONE small front paw raised up to the mouth, as when yawning or covering a yawn, only the paw and forearm, at the position it has in image 2 (an adult version), with the age proportions of image 1.
```

`pfoten/frontal/pfoten-hoch.png` – zweites Bild (im Repo): `entwuerfe/evi/zeichnen/erwachsen/pfoten/frontal/pfoten-hoch.png`
```
Save the result as: entwuerfe/evi/zeichnen/<STUFE>/pfoten/frontal/pfoten-hoch.png
Image 2 (read it from the repo): entwuerfe/evi/zeichnen/erwachsen/pfoten/frontal/pfoten-hoch.png
Requested part: BOTH front paws held up high in front of the body, side by side, as if proudly showing something in the paws (the paws are empty). Only the paws and forearms, at the position they have in image 2 (an adult version), with the age proportions of image 1.
```

`pfoten/frontal/arme-verschraenkt__aufkoerper.png` – zweites Bild (im Repo): `entwuerfe/evi/zeichnen/erwachsen/pfoten/frontal/arme-verschraenkt__aufkoerper.png`
```
Save the result as: entwuerfe/evi/zeichnen/<STUFE>/pfoten/frontal/arme-verschraenkt__aufkoerper.png
Image 2 (read it from the repo): entwuerfe/evi/zeichnen/erwachsen/pfoten/frontal/arme-verschraenkt__aufkoerper.png
Requested part: BOTH front arms CROSSED over the chest in a sulking pose (offended), only the arms and paws, at the position they have in image 2 (an adult version), with the age proportions of image 1.
```

## 26–37. Gesichter (12 Stück)

Alle Gesichter **auf dem leeren Kopf** (Nr. 1). Bild 1 = Referenz (Altersblock), Bild 2 = der fertige leere Kopf aus dem Repo: `entwuerfe/evi/zeichnen/<STUFE>/koepfe/frontal/kopf-rund.png`. Ergebnis speichern unter `entwuerfe/evi/zeichnen/<STUFE>/gesichter/frontal/<Dateiname aus der Tabelle>`. Dazu: Gemeinsamer Anfang, Altersblock und dieser Zusatz:

```
Requested part: ONLY THE FACE for the empty head in image 2: eyes, nose, mouth, eyebrows if any, the two tiny cheek marks and the fur dots on the face as in image 1 – drawn at the exact position of the face of image 1 on the head of image 2. Do NOT draw the head outline, the ears, the forehead tuft, the collar or the body. The face must keep the same size, same black nose, same glossy eyes with square white highlights (unless the eyelids are closed) as in image 1. Expression:
```

| Datei (`gesichter/frontal/…`) | Ausdruck (an den Zusatz anhängen) |
|---|---|
| `gesicht-neutral.png` | calm and neutral: both eyes open with a square white highlight, tiny black nose, small closed mouth in a soft little smile. |
| `gesicht-gluecklich.png` | joyfully happy: both eyes as closed happy upward crescent arcs, open laughing smile with a tiny white tongue, two tiny paired pixel cheek marks. |
| `gesicht-staunen.png` | amazed: big shiny eyes looking up, small round "o" mouth. |
| `gesicht-singen.png` | humming a song: eyes closed in content arcs, small round open singing mouth. |
| `gesicht-traurig.png` | sad: large glossy open eyes, raised inner ends of eyebrows, clearly downturned small mouth, one tiny white tear with a stepped black outline just below one eye. |
| `gesicht-krank.png` | tired and unwell (also used for "sleepy"): heavy half-closed eyelids, worried eyebrows, small closed mouth turned slightly down. No tears, no sweat. |
| `gesicht-schmutzig.png` | dirty and displeased: slightly tired open eyes, small flat displeased mouth, several irregular solid black dirt smudges on one cheek (clearly larger than the normal small fur dots). |
| `gesicht-hungrig.png` | hungry: big open pleading shiny eyes, worried eyebrows with inner ends raised, tiny open round mouth without smile. |
| `gesicht-denken.png` | daydreaming: eyes looking up toward the viewer's upper right, small closed dreamy smile. |
| `gesicht-gaehnen.png` | big yawn: eyes squeezed shut, mouth stretched wide open in a big round yawn with a tiny white tongue. |
| `gesicht-beleidigt.png` | sulking and offended: narrowed eyes looking sideways, eyebrows angled down toward the nose, mouth a small flat or pouting line, cheeks slightly puffed. |
| `gesicht-schlafend.png` | sound asleep: both eyes completely shut as two gentle relaxed downward arcs, tiny peaceful closed smile. |

> Hinweis: `gesicht-muede` aus dem Erwachsenen-Satz brauchen wir nicht mehr (müde und krank teilen sich `gesicht-krank`, Beschluss vom 30.11.).

## 38–40. Zubehör und Muster

`zubehoer/frontal/thermometer.png` – zweites Bild (im Repo): `entwuerfe/evi/zeichnen/erwachsen/zubehoer/frontal/thermometer.png`
```
Save the result as: entwuerfe/evi/zeichnen/<STUFE>/zubehoer/frontal/thermometer.png
Image 2 (read it from the repo): entwuerfe/evi/zeichnen/erwachsen/zubehoer/frontal/thermometer.png
Requested part: ONLY a small diagonal pixel-art thermometer as in image 2, sticking out of the mouth toward the viewer's right, drawn at the position it would have at the mouth of the head in image 1, scaled to fit the age proportions of image 1. Outline only, closed shape.
```

`muster/frontal/muster-schmutz-koerper.png` – zweites Bild (im Repo): `entwuerfe/evi/zeichnen/erwachsen/muster/frontal/muster-schmutz-koerper.png`
```
Save the result as: entwuerfe/evi/zeichnen/<STUFE>/muster/frontal/muster-schmutz-koerper.png
Image 2 (read it from the repo): entwuerfe/evi/zeichnen/erwachsen/muster/frontal/muster-schmutz-koerper.png
Requested part: ONLY the DIRT SMUDGES on the body: several irregular solid black smudges spread over the belly, flanks and front paws of the body in image 1, clearly larger and rougher than the small square fur dots, at the exact positions on the body of image 1. No body outline, no head, no other parts.
```

`muster/frontal/muster-sprenkel.png` (optional)
```
Save the result as: entwuerfe/evi/zeichnen/<STUFE>/muster/frontal/muster-sprenkel.png
Requested part: ONLY the small square FUR DOTS on the body and the ears of image 1 – each dot at exactly the same position as in the reference. Everything else removed (no outlines).
```

---

## Hinweise

- **Falls die KI Teile nicht deckungsgleich ablegt:** weniger Versuche verschwenden – bei Abweichungen schiebe ich sie am PC zurecht (wie bei den Erwachsenen-Teilen, `schiebe=`). Wichtig ist nur: **gleiche Größe und gleiche Pixelraster-Dicke wie die Referenz**.
- **Nie neu zeichnen:** Wenn das Ergebnis Evi anders aussehen lässt als die Referenz (andere Ohren, anderes Gesicht), verwerfen und neu erzeugen – das ist die wichtigste Regel des Projekts.
- **Ohren und Schwanz in anderen Haltungen** (hängend, gesenkt, laufen, schlafend, …) sind **neu gezeichnet**, nicht aus der Referenz zu kopieren. Hier unbedingt gegen die Referenz prüfen: gleiche Größe, gleiche Fellpunkte, gleiche weiße Schwanzspitze.
- Wenn dir Teile fehlen (z. B. `ohr-vorne`-Variante, Muster für Körper in Laufen/Hüpfen), sag Bescheid; Kreuzungen brauchen keine neuen Teile.
