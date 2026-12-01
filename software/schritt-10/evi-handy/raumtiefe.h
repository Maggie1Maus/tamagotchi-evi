// Gemeinsamer Bodenanker, perspektivische Skalierung und Verdeckung für Zimmer/Garten.
#pragma once
#include "assets.h"
struct Raumpunkt { int x, y; };
const int RAUM_HEIM_Y = 194;
struct FigurLage {
  const Bild* bild = nullptr;
  int x = 0, y = 0, w = 0, h = 0, fuss = RAUM_HEIM_Y;
  bool spiegeln = false, garten = false;
} figurLage;
int eviFuss = RAUM_HEIM_Y;
bool raumImBett = false;   // Evi liegt im Tierbett: dann in der alten Größe (bett.ino, raumtiefe.ino)
// Seit 1.12.2026 (Wunsch der Nutzerin): stimmigere Größen. Das Baby war zu groß gegenüber der Mama: Baby −10 %, Erwachsene
// und Oma +15 %, Teenager wie bisher. Park und Dorf rechnen die Erwachsenen zurück (parkAusgleich), damit sie so groß wie die
// Besucher bleiben; im Tierbett gilt die alte Größe.
const int PHASEN_PROZENT[6] = {100, 90, 100, 115, 115, 100};   // EI, BABY, TEEN, ERWACHSEN, OMA, TOT
// Park und Dorf: Erwachsene und Oma wieder auf die alte Größe, damit sie so groß wie die Besucher bleiben (Baby bleibt kleiner)
static inline int parkAusgleich(int ph, int h) { return (ph == 3 || ph == 4) ? h * 100 / PHASEN_PROZENT[ph] : h; }
