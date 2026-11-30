# Bildaufträge: Funke-Bausteine für Baby und Kind (für die Kreuzung Evi × Funke)

Stand: 30. November 2026. Gilt für Baby (`baby/`) und Kind = Teenager (`teenager/`). `<STUFE>` in den Prompts durch `baby` oder `teenager` ersetzen.

## Wie viele Teile? Nicht 40, sondern 11 je Stufe

Funke nutzt **Evis Kopf, Körper, Pfoten, Gesichter und Zubehör**. Eigen sind bei dem erwachsenen Funke nur diese Teile (siehe `erwachsen/posen/funke-sitzen-frontal.txt`):

| Nr. | Baustein | Datei (unter `entwuerfe/evi/zeichnen/<STUFE>/`) | Vorbild (erwachsen) |
|---|---|---|---|
| 1 | Ohren aufrecht | `ohren/frontal/ohr-funke.png` | `erwachsen/ohren/frontal/ohr-funke.png` |
| 2 | Ohren hängend | `ohren/frontal/ohr-funke-haengend.png` | `erwachsen/ohren/frontal/ohr-funke-haengend.png` |
| 3 | Krause | `halsschmuck/frontal/krause-funke.png` | `erwachsen/halsschmuck/frontal/krause-funke.png` |
| 4 | Backenblitze | `muster/frontal/muster-funke-gesicht.png` | `erwachsen/muster/frontal/muster-funke-gesicht.png` |
| 5 | Schwanz sitzend | `schwaenze/frontal/schwanz-funke.png` | `erwachsen/schwaenze/frontal/schwanz-funke.png` |
| 6 | Schwanz gesenkt | `schwaenze/frontal/schwanz-funke-gesenkt.png` | `…/schwanz-funke-gesenkt.png` |
| 7 | Schwanz hüpfen | `schwaenze/frontal/schwanz-funke-huepfen.png` | `…/schwanz-funke-huepfen.png` |
| 8 | Schwanz laufen | `schwaenze/seite/schwanz-funke-laufen.png` | `erwachsen/schwaenze/seite/schwanz-funke-laufen.png` |
| 9 | Schwanz schlafend | `schwaenze/seite/schwanz-funke-schlafend.png` | `…/schwanz-funke-schlafend.png` |
| 10 | Schwanz von hinten | `schwaenze/hinten/schwanz-funke.png` | `erwachsen/schwaenze/hinten/schwanz-funke.png` |
| 11 | Schwanz schnüffeln | `schwaenze/schnueffeln/schwanz-funke.png` | `erwachsen/schwaenze/schnueffeln/schwanz-funke.png` |

Also **11 pro Stufe, 22 insgesamt**. Der erwachsene Funke hat nur eine Krause von vorn, deshalb gibt es für die Krause auch hier nur die Vorderansicht (von hinten und beim Schnüffeln nimmt man Evis Krause).

**Wichtig für Kreuzungen:** Kopf, Körper und Gesicht bleiben Evis Teile. Deshalb muss jedes Funke-Teil an **denselben Ansatzstellen** sitzen wie das passende Evi-Teil (Ohren an den Ohransätzen am Kopf, Schwanz am Schwanzansatz am Körper). So lassen sich Evi-Ohren mit Funke-Schwanz und umgekehrt mischen, ohne dass etwas verrutscht. Dafür bekommt die KI als **drittes Bild** immer das passende Evi-Teil der Stufe, als Maß für Größe und Ansatz.

**Reihenfolge:** Kind (Teenager) erst, wenn die Evi-Teile für Kind liegen (sie fehlen noch). Baby kann sofort.

---

## Gemeinsamer Anfang (immer vorn dran)

```
Use case: modular pixel-art character kit; create ONE new part for a second animal ("Funke", a small electric squirrel-like creature) that must fit onto the existing head and body of the little fox "Evi". Image 1 (read it from the repo): the approved greyscale drawing of Evi at this age stage: use it ONLY for the canvas, scale, head size, pixel grid, outline thickness and exact positions. Image 2 (read it from the repo): the same part for the ADULT Funke, drawn by the artist: copy its DESIGN (shape language, number of fur tufts, zigzag tip, dots) exactly, but scale and adapt it to the age stage of image 1. Image 3 (read it from the repo): the matching part of the same age stage of Evi: use it only to see where this kind of part sits and how big it is; the new Funke part must attach at EXACTLY the same attachment points and have the same overall size class, so that it can replace image 3 on Evi's head or body. Output ONE image with ONLY the requested part, on the same square canvas and at the same position and scale as image 1. Do not redesign Funke: no new details, no different shape language than image 2. Output style: crisp stepped low-resolution PIXEL-ART outlines in solid BLACK on flat pure WHITE background, closed outlines for filled shapes (so they can be filled later), BLACK AND WHITE ONLY, no gray, no colour, no gradients, no shading, no anti-aliasing, no smooth vector lines (image 1 is greyscale: copy only its outlines and details). The part reaches a few pixels into the neighbouring part it attaches to. No caption, no text, no scenery, no other parts, no other characters.
```

## Altersblock – hinten anfügen

**Baby:**
```
Image 1: entwuerfe/evi/zeichnen/baby/vorlagen/evi-baby-gluecklich-graustufen.png. AGE LOCK: infant proportions: oversized round head, tiny squat body, SHORT chubby tail, small ears. Keep everything of the part small and chubby; do not make it teenage or adult.
```

**Kind (Teenager):**
```
Image 1: entwuerfe/evi/zeichnen/teenager/vorlagen/evi-teenager-gluecklich-graustufen.png. AGE LOCK: teenage proportions: slim juvenile body, longer legs, medium-sized tail, lively ears. Not infant, not adult.
```

---

## 1–2. Ohren

**Nr. 1 – `ohren/frontal/ohr-funke.png`** · Bild 2: `entwuerfe/evi/zeichnen/erwachsen/ohren/frontal/ohr-funke.png` · Bild 3: `entwuerfe/evi/zeichnen/<STUFE>/ohren/frontal/ohr-buschel.png`
```
Requested part: BOTH EARS of Funke, upright: small pointed ears with a small inner-ear line and one tiny hair tuft (two short hair strokes) at each tip, as in image 2, both ears in one image (left and right, drawn separately, not mirrored copies if image 2 is not mirrored). Much smaller and pointier than Evi's ears in image 3, but attached at the same two ear-base points at the top sides of the head. No head, no face. Save as: entwuerfe/evi/zeichnen/<STUFE>/ohren/frontal/ohr-funke.png
```

**Nr. 2 – `ohren/frontal/ohr-funke-haengend.png`** · Bild 2: `…/erwachsen/ohren/frontal/ohr-funke-haengend.png` · Bild 3: `…/<STUFE>/ohren/frontal/ohr-buschel-haengend.png`
```
Requested part: BOTH EARS of Funke, DROOPING sideways and down as in image 2 (the same small pointed ears bent outward, tiny hair tufts at the tips), at the same two ear-base points as the drooping ears in image 3. No head, no face. Save as: entwuerfe/evi/zeichnen/<STUFE>/ohren/frontal/ohr-funke-haengend.png
```

## 3–4. Krause und Backenblitze

**Nr. 3 – `halsschmuck/frontal/krause-funke.png`** · Bild 2: `…/erwachsen/halsschmuck/frontal/krause-funke.png` · Bild 3: `…/<STUFE>/halsschmuck/frontal/krause-evi.png`
```
Requested part: Funke's small COLLAR seen from the front: a short, narrow three-lobed fluffy ruff as in image 2 (smaller and simpler than Evi's collar in image 3), sitting at the same neck position under the head as the collar in image 3. Closed outline only. Save as: entwuerfe/evi/zeichnen/<STUFE>/halsschmuck/frontal/krause-funke.png
```

**Nr. 4 – `muster/frontal/muster-funke-gesicht.png`** · Bild 2: `…/erwachsen/muster/frontal/muster-funke-gesicht.png` · Bild 3: `…/<STUFE>/gesichter/frontal/gesicht-gluecklich.png` (zeigt, wo die Wangen sind)
```
Requested part: Funke's two CHEEK LIGHTNING BOLTS only, as in image 2 (one small zigzag bolt on each cheek, mirror-symmetric), placed on the cheeks of the head, to the left and right of the mouth, at the same height as the cheek marks of the face in image 3 (but without drawing the face itself). They must be clearly readable at this tiny size (about 5 by 6 pixels at game scale). No head outline, no face. Save as: entwuerfe/evi/zeichnen/<STUFE>/muster/frontal/muster-funke-gesicht.png
```

## 5–11. Schwanz in 7 Haltungen

Gemeinsamer Satz (nur Haltung, Bild 2, Bild 3 und Speicherpfad tauschen):
```
Requested part: Funke's TAIL only: a big squirrel-style tail as in image 2 (S-shaped, fluffy, zigzag white tip, sparse dots on the dark part), in this pose: <POSE>. Same overall size class as the Evi tail in image 3 (a little bigger is fine, never smaller than image 3), with its base reaching a few pixels into where the body would be, at the same tail-base point as in image 3. No body, no head, no ears. Save as: <PFAD>
```

| Nr. | `<POSE>` | Bild 2 (erwachsen) | Bild 3 (Evi, `<STUFE>`) | `<PFAD>` (unter `entwuerfe/evi/zeichnen/<STUFE>/`) |
|---|---|---|---|---|
| 5 | seated, tail curling up on the viewer's right (as in image 2) | `schwaenze/frontal/schwanz-funke.png` | `schwaenze/frontal/schwanz-buschel.png` | `schwaenze/frontal/schwanz-funke.png` |
| 6 | LOWERED: drooping low toward the ground on the viewer's right | `…/frontal/schwanz-funke-gesenkt.png` | `…/frontal/schwanz-buschel-gesenkt.png` | `schwaenze/frontal/schwanz-funke-gesenkt.png` |
| 7 | FLUNG UP and outward on the viewer's right, as when jumping for joy | `…/frontal/schwanz-funke-huepfen.png` | `…/frontal/schwanz-buschel-huepfen.png` | `schwaenze/frontal/schwanz-funke-huepfen.png` |
| 8 | SIDE VIEW, walking to the viewer's LEFT: tail trailing behind on the viewer's RIGHT, base on its left end | `schwaenze/seite/schwanz-funke-laufen.png` | `schwaenze/seite/schwanz-buschel-laufen.png` | `schwaenze/seite/schwanz-funke-laufen.png` |
| 9 | LYING asleep: curled flat on the ground around the sleeping body | `schwaenze/seite/schwanz-funke-schlafend.png` | `schwaenze/seite/schwanz-buschel-schlafend.png` | `schwaenze/seite/schwanz-funke-schlafend.png` |
| 10 | seen from BEHIND: lying in front of the body, curled on the floor toward the viewer's right | `schwaenze/hinten/schwanz-funke.png` | `schwaenze/hinten/schwanz-buschel.png` | `schwaenze/hinten/schwanz-funke.png` |
| 11 | SNIFFING pose: raised and held up and out behind the raised rear end | `schwaenze/schnueffeln/schwanz-funke.png` | `schwaenze/schnueffeln/schwanz-buschel.png` | `schwaenze/schnueffeln/schwanz-funke.png` |

Pfade bei Bild 2: unter `entwuerfe/evi/zeichnen/erwachsen/`; bei Bild 3: unter `entwuerfe/evi/zeichnen/<STUFE>/`.

---

## Danach: Kreuzung prüfen

Wenn die Teile da sind, baue ich Mischungen aus Evi und Funke (z. B. Evi-Ohren + Funke-Schwanz, Funke-Ohren + Evi-Schwanz) in allen sieben Haltungen und prüfe, ob alles an den Ansatzstellen sitzt. Was nicht passt, schiebe ich am PC zurecht oder lasse es neu erzeugen.
