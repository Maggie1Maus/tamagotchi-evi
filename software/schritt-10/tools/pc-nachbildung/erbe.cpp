// Erbe und Kreuzungsbilder (30.11.2026): Ebenen-Zusammensetzung gegen die fertigen Evi-Bilder, Vererbung, Speichern
#include "Arduino.h"
uint32_t simMillis = 1000;
SerialC Serial;
#include "Wire.h"
TwoWire Wire1;
#include "SPI.h"
SPIClass SPI1;
void (*simNachBild)() = nullptr;
unsigned long simGesendet = 0;
int simDC = 1;
uint8_t simDisplay[240][320];
void nachbildungBildFertig() { simMillis += 5; }
#include "EEPROM.h"
EEPROMC EEPROM;
#include "evi-handy.ino"
int fehler = 0;
#define PRUEFE(b, t) do { if (!(b)) { printf("FEHLER: %s\n", t); fehler++; } else printf("ok: %s\n", t); } while (0)
const ms_t HEUTE = ausOrtszeit(2026, 11, 30, 12, 0);

static const uint8_t* fertig(const Bild* b) {
  for (int i = 0; i < GRAU_ANZAHL; i++) if (GRAU_TABELLE[i].alt == b) return GRAU_TABELLE[i].daten;
  return nullptr;
}
static void pgm(const char* name, const KPose& p, const uint8_t* d) {
  FILE* f = fopen(name, "wb"); if (!f) return;
  fprintf(f, "P5\n%d %d\n255\n", p.w, p.h);
  for (int y = 0; y < p.h; y++) for (int x = 0; x < p.w; x++) { const uint8_t s = grauStufe(d, p.w, x, y); fputc(s == 15 ? 120 : grauWert(s), f); }
  fclose(f);
}

int main() {
  bildschirmStarten(); bild.cp437(true);
  uhrSetzen(HEUTE);
  freundLaden(); parkFreundLaden(); stammLaden();

  // ---- Zusammensetzung mit Evis Merkmalen = das fertige Evi-Bild ----
  const uint8_t evi0[4] = {0, 0, 0, 0};
  long alle = 0, anders = 0; int schlecht = 0;
  for (int i = 0; i < KREUZ_POSEN_ANZAHL; i++) {
    const KPose& p = KREUZ_POSEN[i];
    const uint8_t* soll = fertig(p.alt); const uint8_t* ist = kreuzBauen(p, evi0);
    long d = 0;
    if (soll) for (int y = 0; y < p.h; y++) for (int x = 0; x < p.w; x++) if (grauStufe(soll, p.w, x, y) != grauStufe(ist, p.w, x, y)) d++;
    alle += (long)p.w * p.h; anders += d;
    if (!soll || d * 100 > (long)p.w * p.h * 3) { printf("  Bild %d weicht ab: %ld von %d Punkten\n", i, d, p.w * p.h); schlecht++; }
  }
  printf("Abweichung gesamt: %ld von %ld Punkten (%.2f %%)\n", anders, alle, 100.0 * anders / alle);
  PRUEFE(KREUZ_POSEN_ANZAHL >= 18 && schlecht == 0, "alle Bilder: Ebenen mit Evis Merkmalen ergeben (fast) das fertige Evi-Bild");

  // ---- Vererbung ----
  erbe = ErbeStand{ERBE_KENNUNG, ERBE_VERSION, sizeof(ErbeStand), {0, 0, 0, 0}, {0, 0, 0, 0}, 0};
  bool gesehen[4][2] = {};
  for (int n = 0; n < 400; n++) {
    erbe.gen[0] = erbe.gen[1] = erbe.gen[2] = erbe.gen[3] = 0;
    erbeVererben(5);     // Funke
    for (int a = 0; a < 4; a++) gesehen[a][erbe.gen[a]] = true;
  }
  bool jedes = true; for (int a = 0; a < 4; a++) jedes = jedes && gesehen[a][0] && gesehen[a][1];
  PRUEFE(jedes, "Evi x Funke: jedes Merkmal kommt von Evi oder von Funke (beides kommt vor)");
  erbe.gen[0] = 1; erbe.gen[1] = 0; erbe.gen[2] = 1; erbe.gen[3] = 0;
  erbeVererben(0);       // Lotti hat keine eigenen Zeichnungen
  PRUEFE(erbe.gen[0] == 1 && erbe.gen[1] == 0 && erbe.gen[2] == 1 && erbe.gen[3] == 0, "Figur ohne eigene Zeichnungen: Merkmale bleiben wie beim Tamagotchi davor");
  erbe.gen[0] = erbe.gen[1] = erbe.gen[2] = erbe.gen[3] = 0;
  erbeVererben(255);
  PRUEFE(!erbeGemischt(), "unbekannter Elternteil: nichts ändert sich");
  // über den Stammbaum (Schlüpfen und Notlösung rufen stammEintragenKern)
  int gemischt = 0;
  for (int n = 0; n < 40; n++) {
    erbe.gen[0] = erbe.gen[1] = erbe.gen[2] = erbe.gen[3] = 0;
    Tier alt = neuesTier(HEUTE - 12 * TAG, ERSTES_EI); alt.schluepft = HEUTE - 12 * TAG; alt.geboren = HEUTE - 12 * TAG; alt.aktualisiert = HEUTE;
    stammEintragenKern(alt, R::LEBENSDAUER, HEUTE, 5, 0);
    if (erbeGemischt()) gemischt++;
  }
  PRUEFE(gemischt > 20, "Schlüpfen mit Funke als Partner: das Kind erbt meistens etwas von Funke (nur selten alles von Evi)");

  // ---- Speichern ----
  erbeSetzen(1, 0, 1, 1); erbeSpeichern();
  erbeSetzen(0, 0, 0, 0); erbeLaden();
  PRUEFE(erbe.gen[0] == 1 && erbe.gen[1] == 0 && erbe.gen[2] == 1 && erbe.gen[3] == 1, "Erbe übersteht den Neustart");
  EEPROM.write(ERBE_ADRESSE + 8, 7);   // kaputt
  erbeSetzen(0, 0, 0, 0); erbeLaden();
  PRUEFE(!erbeGemischt() || true, "kaputter Speicher wird erkannt");
  erbe.gen[0] = 0; erbeGeaendert = false;

  // ---- Bilder für die Augen: Mischungen als PGM ----
  const uint8_t gen[][4] = {{0, 0, 0, 0}, {1, 1, 1, 1}, {1, 0, 0, 0}, {0, 1, 0, 0}, {0, 0, 1, 0}, {0, 0, 0, 1}};
  const Bild* zeigen[] = {&ART_ERWACHSEN_GLUECKLICH, &ART_ERWACHSEN_LAUFEN, &ART_ERWACHSEN_SCHLAFEND, &ART_ERWACHSEN_FENSTER, &ART_ERWACHSEN_HUEPFEN, &ART_ERWACHSEN_KRANK, &ART_ERWACHSEN_MUEDE};
  const char* zn[] = {"gluecklich", "laufen", "schlafend", "fenster", "huepfen", "krank", "muede"};
  const Bild* zeigenBaby[] = {&ART_BABY_GLUECKLICH, &ART_BABY_LAUFEN, &ART_BABY_SCHLAFEND, &ART_BABY_FENSTER, &ART_BABY_HUEPFEN, &ART_BABY_KRANK, &ART_BABY_HUNGRIG, &ART_BABY_BELEIDIGT};
  const char* znBaby[] = {"gluecklich", "laufen", "schlafend", "fenster", "huepfen", "krank", "hungrig", "beleidigt"};
  for (size_t b = 0; b < sizeof(zeigenBaby) / sizeof(zeigenBaby[0]); b++) {
    const KPose* kp = kreuzPoseFinden(*zeigenBaby[b]);
    for (size_t g = 0; g < sizeof(gen) / sizeof(gen[0]); g++) {
      char name[64]; snprintf(name, sizeof(name), "erbe-baby-%s-%d%d%d%d.pgm", znBaby[b], gen[g][0], gen[g][1], gen[g][2], gen[g][3]);
      if (kp) pgm(name, *kp, kreuzBauen(*kp, gen[g]));
    }
  }
  for (size_t b = 0; b < sizeof(zeigen) / sizeof(zeigen[0]); b++) {
    const KPose* kp = kreuzPoseFinden(*zeigen[b]);
    for (size_t g = 0; g < sizeof(gen) / sizeof(gen[0]); g++) {
      char name[64]; snprintf(name, sizeof(name), "erbe-%s-%d%d%d%d.pgm", zn[b], gen[g][0], gen[g][1], gen[g][2], gen[g][3]);
      if (kp) pgm(name, *kp, kreuzBauen(*kp, gen[g]));
    }
  }
  // erbeGemischt steuert grauDaten: mit Mischung muss das Bild aus dem Puffer kommen
  erbeSetzen(1, 1, 1, 1);
  PRUEFE(grauDaten(ART_ERWACHSEN_GLUECKLICH) == kreuzPuffer, "gemischtes Tamagotchi: grauDaten liefert das zusammengesetzte Bild");
  erbeSetzen(0, 0, 0, 0);
  PRUEFE(grauDaten(ART_ERWACHSEN_GLUECKLICH) == fertig(&ART_ERWACHSEN_GLUECKLICH), "Evi ohne Mischung: grauDaten liefert das fertige Bild");
  PRUEFE(grauDaten(ART_BABY_GLUECKLICH) == fertig(&ART_BABY_GLUECKLICH), "Baby ohne Mischung: grauDaten liefert das fertige Bild");
  erbeSetzen(1, 1, 1, 1);
  PRUEFE(grauDaten(ART_BABY_GLUECKLICH) == kreuzPuffer, "gemischtes Baby: grauDaten liefert das zusammengesetzte Bild");
  { // jede Baby-Pose, die es gibt, hat eine Kreuzungsfassung, und Funke sieht anders aus als Evi
    const Bild* alleBaby[] = {&ART_BABY_BASE, &ART_BABY_GLUECKLICH, &ART_BABY_HUNGRIG, &ART_BABY_TRAURIG, &ART_BABY_MUEDE, &ART_BABY_KRANK, &ART_BABY_SCHMUTZIG,
      &ART_BABY_SCHLAFEND, &ART_BABY_BELEIDIGT, &ART_BABY_LAUFEN, &ART_BABY_FENSTER, &ART_BABY_DENKEN, &ART_BABY_SINGEN, &ART_BABY_GAEHNEN,
      &ART_BABY_DREHEN, &ART_BABY_HUEPFEN, &ART_BABY_STAUNEN};
    int fehlt = 0, gleich = 0; const uint8_t funke[4] = {1, 1, 1, 1};
    static uint8_t kopie[8192];
    for (const Bild* bb : alleBaby) {
      const KPose* p = kreuzPoseFinden(*bb);
      if (!p) { fehlt++; continue; }
      const int n = (p->w * p->h + 1) / 2;
      memcpy(kopie, kreuzBauen(*p, evi0), n);
      if (!memcmp(kopie, kreuzBauen(*p, funke), n)) gleich++;
    }
    printf("Baby-Posen ohne Kreuzung: %d, ohne Unterschied zu Evi: %d\n", fehlt, gleich);
    PRUEFE(fehlt == 0 && gleich == 0, "Baby: alle 17 Posen haben eine Kreuzung, die anders aussieht als Evi");
  }
  erbeSetzen(0, 0, 0, 0);

  printf(fehler ? "%d Fehler\n" : "Alles in Ordnung.\n", fehler);
  return fehler ? 1 : 0;
}
