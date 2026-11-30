#!/usr/bin/env python3
"""Baut die neuen Spielbilder der erwachsenen Evi aus den Teilen und legt sie nach
entwuerfe/evi/graustufen-neu/Sprites/04-Erwachsen/<bild>.png (Graustufen, Alpha).
Jedes Bild bekommt die Groesse des gleichnamigen alten Bildes im Spiel (Evi-Graustufen.zip), damit das Spiel
es ohne Aenderung nutzt. Massstab: wie die normale Evi (114 x 116), nur kleiner wenn die Figur sonst nicht
in die alte Flaeche passt. Bilder, die hier fehlen (schlafend, drehen, fenster, huepfen, garten-schnuppern,
garten-untersuchen), bleiben die alten aus der ZIP.
Aufruf: python3 spiel-sprites.py   (dauert etwa 2 Minuten)
Baby (Teile aus ../../baby/, 720er Raster): python3 spiel-sprites.py baby [bild ...]
  schreibt nach graustufen-neu/Sprites/02-Baby/; die Groessen kommen aus den Spielbildern (assets.h, momente.h)."""
import io, os, sys, zipfile, numpy as np
from PIL import Image
import zusammensetzen as z

REPO = os.path.abspath(os.path.join(z.W, '..', '..', '..', '..'))
ZIP = os.path.join(REPO, 'entwuerfe/evi/graustufen-vorschau/Evi-Graustufen.zip')
AUS = os.path.join(REPO, 'entwuerfe/evi/graustufen-neu/Sprites/04-Erwachsen')

OB, OH = 'ohr-buschel', 'ohr-buschel-haengend'
SB, SG = 'schwanz-buschel', 'schwanz-buschel-gesenkt'
K, KP, KV = 'koerper-sitzend', 'koerper-sitzend-ohne-pfote-links', 'koerper-sitzend-ohne-vorderpfoten'
LAUF = dict(ansichten={'koerper': 'seite', 'schwanz': 'seite'}, schiebe={'kopf': (28, 0)}, koerper_zu=False)
SCHN = dict(ansicht='schnueffeln', ansichten={'ohr': 'frontal'}, ohr_vor_koerper=True, kopf=None, krause_ohne_kopf=(900, 950), koerper_zu=False)
# Bild: (Gesicht, Ohren, Schwanz, Koerper, Pfoten). Thermometer und Schmutzflecken fehlen noch.
REZEPTE = {
    'ruhe': ('neutral', OB, SB, K, None), 'gluecklich': ('gluecklich', OB, SB, K, None), 'staunen': ('staunen', OB, SB, K, None),
    'singen': ('singen', OH, SB, K, None), 'traurig': ('traurig', OH, SG, K, None),
    'muede': ('krank', OH, SG, K, None), 'krank': ('krank', OH, SG, K, None, dict(zubehoer=['thermometer'])),
    'schmutzig': ('schmutzig', OH, SG, K, None, dict(muster_koerper='muster-schmutz-koerper')),
    'hungrig': ('hungrig', OH, SG, KP, 'pfote-finger'), 'denken': ('denken', OB, SB, KP, 'pfote-finger'),
    'gaehnen': ('gaehnen', OH, SB, KP, 'pfote-gesicht'),
    'beleidigt': ('beleidigt', OH, SG, KV, 'arme-verschraenkt__aufkoerper'),
    'garten-zeigen': ('gluecklich', OB, SB, KV, 'pfoten-hoch'),
    'drehen': ('gluecklich', OB, SB, K, None),   # Evi dreht sich nur (das Spiel spiegelt sie), kein eigener Koerper noetig
    # schlafend: Koerper und Schwanz liegend (seite/), Kopf mit Schlafgesicht und haengende Ohren von vorn, nicht geschoben
    'schlafend': ('schlafend', OH, 'schwanz-buschel-schlafend', 'koerper-schlafend', None,
                  dict(ansichten={'koerper': 'seite', 'schwanz': 'seite'}, koerper_zu=False, ohr_vor_koerper=True)),
    # fenster: Rueckansicht; Kopf und Ohren (nur Umriss, innen gefuellt) von vorn, kein Gesicht
    'fenster': (None, OB, SB, 'koerper-sitzend', None,
                dict(ansicht='hinten', ansichten={'kopf': 'frontal', 'ohr': 'frontal'}, ohr_umriss=True)),
    # garten-schnuppern: alles aus schnueffeln/ (Kopf mit Gesicht steckt im Koerper, Ohren von vorn hinter dem Kopf); die Krause wird im Kopf ausgeschnitten (nur die Fellbueschel an den Seiten bleiben).
    # garten-untersuchen ist dasselbe Bild (Wunsch der Nutzerin 30.11.: erstmal nur die Schnueffel-Haltung).
    'garten-schnuppern': (None, OB, SB, 'koerper-schnueffeln', None, SCHN),
    'garten-untersuchen': (None, OB, SB, 'koerper-schnueffeln', None, SCHN),
    'huepfen': ('gluecklich', OB, 'schwanz-buschel-huepfen', 'koerper-huepfen', None),
    # laufen: Koerper und Schwanz von der Seite, Kopf/Gesicht/Ohren/Krause von vorn und per Posen-Vorgabe geschoben
    # (posen/evi-laufen-seite.txt). laufen = froehlich mit offenem Mund (nur die ersten Sekunden), laufen-muede = danach.
    'laufen': ('gluecklich', OB, 'schwanz-buschel-laufen', 'koerper-laufen', None, LAUF),
    'laufen-muede': ('krank', OH, 'schwanz-buschel-laufen', 'koerper-laufen', None, LAUF),
}

# Baby: gleiche Rezepte, aber Teile aus baby/ (Evis neue Bausteine). Besonderheiten:
#  - kein Schieben beim Laufen, keine Naht zwischen den Vorderbeinen (koerper_zu=False, Koordinaten gelten nur fuer Erwachsene)
#  - Schnueffeln: Ohren aus ohren/schnueffeln/ (schon verschoben), liegen hinter dem Kopf; Krause hinter dem Koerper (unsichtbar)
BABY_LAUF = dict(ansichten={'koerper': 'seite', 'schwanz': 'seite'}, schiebe={}, koerper_zu=False)
BABY_SCHN = dict(ansicht='schnueffeln', ansichten={'ohr': 'schnueffeln'}, kopf=None, hals_hinter_koerper=True, koerper_zu=False,
                 ohr_vor_koerper=False, krause_ohne_kopf=None)
BABY_SONDER = {'laufen': BABY_LAUF, 'laufen-muede': BABY_LAUF, 'garten-schnuppern': BABY_SCHN, 'garten-untersuchen': BABY_SCHN}

def groessen_aus_spiel():
    import re
    g = {}
    sk = os.path.join(REPO, 'software/schritt-10/evi-handy')
    for datei in ('assets.h', 'momente.h', 'pausiert-garten/gartenbilder.h'):
        pfad = os.path.join(sk, datei)
        if os.path.exists(pfad):
            for m in re.finditer(r'static const Bild (\w+) = \{(\d+), (\d+),', open(pfad, encoding='utf-8').read()):
                g[m.group(1)] = (int(m.group(2)), int(m.group(3)))
    return g

BABY_ZUSTAND = {'ruhe': 'BASE', 'gluecklich': 'GLUECKLICH', 'hungrig': 'HUNGRIG', 'traurig': 'TRAURIG', 'muede': 'MUEDE', 'krank': 'KRANK',
                'schmutzig': 'SCHMUTZIG', 'schlafend': 'SCHLAFEND', 'beleidigt': 'BELEIDIGT', 'denken': 'DENKEN', 'drehen': 'DREHEN',
                'fenster': 'FENSTER', 'gaehnen': 'GAEHNEN', 'huepfen': 'HUEPFEN', 'laufen': 'LAUFEN', 'singen': 'SINGEN', 'staunen': 'STAUNEN',
                'laufen-muede': 'LAUFEN', 'garten-schnuppern': 'SCHNUPPERN', 'garten-untersuchen': 'UNTERSUCHEN', 'garten-zeigen': 'ZEIGEN'}

def baby_extra(name):
    """Zusatzangaben fuer z.bauen beim Baby (Baby-Vorgaben gehen vor den Erwachsenen-Vorgaben)."""
    ex = dict(koerper_zu=False); rez = REZEPTE[name]; ex.update(rez[5] if len(rez) > 5 else {}); ex.update(BABY_SONDER.get(name, {}))
    return ex

def main_baby(nur):
    global AUS
    z.W = os.path.join(REPO, 'entwuerfe/evi/zeichnen/baby')
    AUS = os.path.join(REPO, 'entwuerfe/evi/graustufen-neu/Sprites/02-Baby')
    os.makedirs(AUS, exist_ok=True)
    gr = groessen_aus_spiel()
    zust = {'ruhe': 'BASE', 'gluecklich': 'GLUECKLICH', 'hungrig': 'HUNGRIG', 'traurig': 'TRAURIG', 'muede': 'MUEDE', 'krank': 'KRANK',
            'schmutzig': 'SCHMUTZIG', 'schlafend': 'SCHLAFEND', 'beleidigt': 'BELEIDIGT', 'denken': 'DENKEN', 'drehen': 'DREHEN',
            'fenster': 'FENSTER', 'gaehnen': 'GAEHNEN', 'huepfen': 'HUEPFEN', 'laufen': 'LAUFEN', 'singen': 'SINGEN', 'staunen': 'STAUNEN',
            'laufen-muede': 'LAUFEN', 'garten-schnuppern': 'SCHNUPPERN', 'garten-untersuchen': 'UNTERSUCHEN', 'garten-zeigen': 'ZEIGEN'}
    def groesse(name):
        k = ('GA_BABY_' if name.startswith('garten-') else 'ART_BABY_') + zust[name]
        return gr[k]
    def bau(name):
        ge, oh, sw, ko, pf, *_ = REZEPTE[name]
        ex = baby_extra(name)
        return z.bauen('gesicht-' + ge if ge else None, oh, sw, koerper=ko, pfoten=pf, **ex)
    g0, a0 = bau('gluecklich')
    w0, h0 = groesse('gluecklich')
    ys, xs = np.nonzero(a0 * 255 > 60)
    cell0 = max((xs.max() + 1 - xs.min()) / w0, (ys.max() + 1 - ys.min()) / h0)
    for name in REZEPTE:
        if nur and name not in nur: continue
        if name == 'laufen-muede': continue          # gibt es nur fuer Erwachsene (Spiel: laufBild())
        g, a = bau(name)
        w, h = groesse(name)
        ys, xs = np.nonzero(a * 255 > 60); x0, x1, y0, y1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1
        cell = max((x1 - x0) / w, (y1 - y0) / h, cell0)
        ox = (x0 + x1) / 2 - w * cell / 2; oy = y1 - h * cell
        Image.fromarray(z.raster(g, a, cell, ox, oy, w, h), 'RGBA').save(os.path.join(AUS, name + '.png'))
        print(f'{name:18s} {w}x{h}  Massstab {cell0 / cell * 100:.0f}%', flush=True)

def main():
    nur = sys.argv[1:]
    if nur and nur[0] == 'baby':
        return main_baby(nur[1:])
    zf = zipfile.ZipFile(ZIP)
    os.makedirs(AUS, exist_ok=True)
    g0, a0 = z.bauen('gesicht-neutral', OB, SB)
    cell0, _, _ = z.standard_raster(g0, a0)
    for name, (ge, oh, sw, ko, pf, *extra) in REZEPTE.items():
        if nur and name not in nur: continue
        g, a = z.bauen('gesicht-' + ge if ge else None, oh, sw, koerper=ko, pfoten=pf, **(extra[0] if extra else {}))
        alt = {'ruhe': 'gluecklich', 'laufen-muede': 'laufen'}.get(name, name)           # ruhe gibt es in der ZIP nicht: Groesse von glücklich
        w, h = Image.open(io.BytesIO(zf.read(f'Sprites/04-Erwachsen/{alt}.png'))).size
        ys, xs = np.nonzero(a * 255 > 60); x0, x1, y0, y1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1
        cell = max((x1 - x0) / w, (y1 - y0) / h, cell0)          # nie groesser als die normale Evi
        ox = (x0 + x1) / 2 - w * cell / 2; oy = y1 - h * cell     # mittig, Fuesse unten
        Image.fromarray(z.raster(g, a, cell, ox, oy, w, h), 'RGBA').save(os.path.join(AUS, name + '.png'))
        print(f'{name:14s} {w}x{h}  Massstab {cell0 / cell * 100:.0f}%', flush=True)

if __name__ == '__main__': main()
