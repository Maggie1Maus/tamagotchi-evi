// Erbe (30.11.2026, nur Waveshare): Ohren, Schwanz, Krause und Gesichtsmuster des jetzigen Tamagotchis.
// Evi hat überall Fassung 0. Schlüpft ein Baby von Evi und einer Figur mit eigenen Zeichnungen (Funke), erbt es jedes Merkmal
// zufällig von einem Elternteil. Die erwachsene Gestalt wird daraus zusammengesetzt (grau.h, kreuzung.h aus tools/make-kreuzung.py).
// Seit 1.12.2026 zeigen Baby und Erwachsene die Mischung (kreuzung.h hat beide Stufen); der Teenager bleibt Evi, bis seine Teile da sind.
// Das Tamagotchi davor behält sein Aussehen (erbe.vorige), solange es im Zimmer lebt.
// Das Erbe wird einmal beim Schlüpfen ausgewürfelt, im EEPROM gespeichert und gilt dann für das ganze Leben dieses Tamagotchis.
#pragma once
#include "kreuzung.h"

const uint32_t ERBE_KENNUNG = 0x45524245;   // "ERBE"
const uint16_t ERBE_VERSION = 1;
const int ERBE_ADRESSE = 2500;              // frei (zwischen Haushalt und Zimmer, 2290–3328)
struct ErbeStand {
  uint32_t kennung;
  uint16_t version, groesse;
  uint8_t gen[4];            // Fassung von Ohren, Schwanz, Krause, Gesichtsmuster (0 = Evi)
  uint8_t vorige[4];         // Merkmale des Tamagotchis davor (Mama/Papa im Zimmer); 0 = Evi. Seit 1.12.2026 (vorher reserviert, immer 0)
  uint32_t pruefsumme;
};
ErbeStand erbe = {ERBE_KENNUNG, ERBE_VERSION, sizeof(ErbeStand), {0, 0, 0, 0}, {0, 0, 0, 0}, 0};
bool erbeGeaendert = false;

// Welche Merkmale gerade gezeichnet werden: normal die des jetzigen Tamagotchis; für das Tamagotchi davor (Mama im Zimmer)
// zeigt erbeAnsicht auf erbe.vorige. Nach dem Zeichnen wieder auf nullptr setzen.
const uint8_t* erbeAnsicht = nullptr;
static inline const uint8_t* erbeGenJetzt() { return erbeAnsicht ? erbeAnsicht : erbe.gen; }
static inline bool erbeGenGemischt(const uint8_t* g) { return g[0] | g[1] | g[2] | g[3]; }
bool erbeGemischt() { return erbeGenGemischt(erbeGenJetzt()); }

void erbeLaden() {
  ErbeStand e;
  uint8_t* b = (uint8_t*)&e;
  for (size_t i = 0; i < sizeof(e); i++) b[i] = EEPROM.read(ERBE_ADRESSE + i);
  bool gut = e.kennung == ERBE_KENNUNG && e.version == ERBE_VERSION && e.groesse == sizeof(ErbeStand) &&
             e.pruefsumme == pruefsumme(b, offsetof(ErbeStand, pruefsumme));
  for (int i = 0; i < 4; i++) if (e.gen[i] >= KREUZ_TAMAS) gut = false;
  if (gut) erbe = e;
  erbeGeaendert = false;
}

void erbeSpeichern() {
  if (!erbeGeaendert) return;
  erbe.pruefsumme = pruefsumme((const uint8_t*)&erbe, offsetof(ErbeStand, pruefsumme));
  const uint8_t* b = (const uint8_t*)&erbe;
  bool anders = false;
  for (size_t i = 0; i < sizeof(erbe); i++)
    if (EEPROM.read(ERBE_ADRESSE + i) != b[i]) { EEPROM.write(ERBE_ADRESSE + i, b[i]); anders = true; }
  if (anders) EEPROM.commit();
  erbeGeaendert = false;
}

// Das Baby erbt jedes Merkmal zufällig von dem Tamagotchi davor (erbe) oder von der Figur `figur` (Nummer wie BESUCH_NAME,
// 255 = unbekannt). Hat die Figur keine eigenen Zeichnungen (KREUZ_FIGUR = 255), bleibt das Merkmal wie beim Tamagotchi davor.
void erbeVererben(int figur) {
  // Mama behält ihre Merkmale: Sie werden gemerkt, bevor das Baby seine bekommt (Wunsch der Nutzerin 1.12.2026)
  memcpy(erbe.vorige, erbe.gen, 4);
  for (int a = 0; a < 4; a++) {
    const uint8_t vom = (figur >= 0 && figur < 20) ? KREUZ_FIGUR[figur][a] : 255;
    if (vom != 255 && vom < KREUZ_TAMAS && random(2)) erbe.gen[a] = vom;
  }
  erbeGeaendert = true;
}

// Merkmale selbst festlegen (für Tests)
void erbeSetzen(uint8_t o, uint8_t s, uint8_t k, uint8_t m) {
  erbe.gen[0] = o; erbe.gen[1] = s; erbe.gen[2] = k; erbe.gen[3] = m; erbeGeaendert = true;
}
