// Graustufen-Bilder von Evi zeichnen (seit 25.11.2026). Die Bilddaten stehen in evigrau.h (4 Bit je Punkt,
// 15 = durchsichtig). Zu jedem vorhandenen Schwarz-Weiß-Bild gibt es höchstens ein Graustufen-Bild gleicher Größe;
// das Schwarz-Weiß-Bild bleibt für Trefferprüfung und Verdeckung zuständig. Symbole ohne Graustufen-Gegenstück
// werden wie bisher schwarz-weiß gezeichnet. Das Zimmer hat eigene Ebenen mit separaten Alpha-Masken.
#pragma once
#include "evigrau.h"
#include "spielgrau.h"

// Kreuzungen (erbe.h, kreuzung.h): Das Bild der erwachsenen Evi wird aus Ebenen zusammengesetzt, sobald das Tamagotchi Merkmale
// von einer anderen Figur geerbt hat. Fassung 0 jeder Ebene ist Evi. Ergebnis in einem Zwischenspeicher gleicher Größe wie das Bild.
static uint8_t kreuzPuffer[8192];
static const KPose* kreuzPoseFinden(const Bild& b) {
  for (int i = 0; i < KREUZ_POSEN_ANZAHL; i++) if (KREUZ_POSEN[i].alt == &b) return &KREUZ_POSEN[i];
  return nullptr;
}
static const uint8_t* kreuzBauen(const KPose& p, const uint8_t gen[4]) {
  static const KPose* letztePose = nullptr;
  static uint8_t letzteGen[4] = {255, 255, 255, 255};
  if (letztePose == &p && !memcmp(letzteGen, gen, 4)) return kreuzPuffer;
  const int n = (p.w * p.h + 1) / 2;
  memset(kreuzPuffer, 0xFF, n);
  for (int k = 0; k < p.n; k++) {
    const KEbene& e = p.e[k];
    int v = e.art < 0 ? 0 : gen[e.art];
    if (v >= e.anz) v = 0;
    const KSprite& s = e.v[v];
    if (!s.d) continue;
    for (int y = 0; y < s.h; y++)
      for (int x = 0; x < s.w; x++) {
        const uint8_t st = (((y * s.w + x) & 1) ? (s.d[(y * s.w + x) >> 1] & 15) : (s.d[(y * s.w + x) >> 1] >> 4));
        if (st == 15) continue;
        const int i = (s.y + y) * p.w + s.x + x;
        uint8_t& by = kreuzPuffer[i >> 1];
        by = (i & 1) ? ((by & 0xF0) | st) : ((by & 0x0F) | (st << 4));
      }
  }
  letztePose = &p; memcpy(letzteGen, gen, 4);
  return kreuzPuffer;
}

// Graustufen-Daten zu einem Bild oder nullptr
static const uint8_t* grauDaten(const Bild& b) {
  if (erbeGemischt()) if (const KPose* kp = kreuzPoseFinden(b)) return kreuzBauen(*kp, erbeGenJetzt());
  static const Bild* letzte = nullptr;
  static const uint8_t* letzteDaten = nullptr;
  if (&b == letzte) return letzteDaten;
  letzte = &b; letzteDaten = nullptr;
  for (int i = 0; i < GRAU_ANZAHL; i++) if (GRAU_TABELLE[i].alt == &b) { letzteDaten = GRAU_TABELLE[i].daten; break; }
  if (!letzteDaten) for (int i = 0; i < SPIEL_GRAU_ANZAHL; i++) if (SPIEL_GRAU_TABELLE[i].alt == &b) { letzteDaten = SPIEL_GRAU_TABELLE[i].daten; break; }
  return letzteDaten;
}

// Halbbyte (0–15) an Stelle x, y eines Bildes der Breite w
static inline uint8_t grauStufe(const uint8_t* d, int w, int x, int y) {
  const int i = y * w + x;
  const uint8_t v = d[i >> 1];
  return (i & 1) ? (v & 15) : (v >> 4);
}

// Zeichenwert (0–255, nie 1) zu einem Halbbyte 0–14
static inline uint16_t grauWert(int stufe) { const int v = stufe * 255 / 14; return v == 1 ? 0 : v; }

// Ein Zielpunkt eines verkleinerten Bildes: Mittel über den Quellbereich [x0,x1) × [y0,y1). false = durchsichtig
// (weniger als die Hälfte der Quellpunkte deckt).
static bool grauMitteln(const uint8_t* d, int bw, int x0, int x1, int y0, int y1, uint16_t& wert) {
  int deckt = 0, alle = 0, summe = 0;
  for (int y = y0; y < y1; y++)
    for (int x = x0; x < x1; x++) {
      alle++;
      const uint8_t s = grauStufe(d, bw, x, y);
      if (s != 15) { deckt++; summe += s; }
    }
  if (deckt * 2 < alle || deckt == 0) return false;
  wert = grauWert((summe * 2 + deckt) / (2 * deckt));
  return true;
}
