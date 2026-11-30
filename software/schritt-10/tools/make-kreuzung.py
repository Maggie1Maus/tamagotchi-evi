#!/usr/bin/env python3
"""Baut die Kreuzungs-Bilder der erwachsenen Evi und des Babys: evi-handy/kreuzung.h.
Das Kind von Evi und einem Tamagotchi mit eigenen Zeichnungen (entwuerfe/evi/zeichnen/erwachsen/merkmale.json, bisher Funke)
erbt Ohren, Schwanz, Krause und Gesichtsmuster zufaellig von einem Elternteil. Damit das Spiel jede Mischung zeichnen kann,
werden die Bilder der erwachsenen Evi in Ebenen zerlegt: feste Ebenen (Koerper, Kopf, Gesicht, ...) und Merkmal-Ebenen
(Ohren, Schwanz, Krause, Muster) mit je einer Fassung pro Tamagotchi. Das Spiel legt die Ebenen zur Laufzeit uebereinander.
Das Baby (Teile aus zeichnen/baby/, Funke-Teile dort ebenfalls) bekommt dieselben Ebenen; die Spiel-Bilder tragen die Namen ART_BABY_*.
Aufruf: python3 make-kreuzung.py [erwachsen|baby] [pose ...]   (dauert einige Minuten, nutzt mehrere Prozessoren)"""
import importlib.util, io, json, os, sys, zipfile
from multiprocessing import Pool
import numpy as np
from PIL import Image

HIER = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HIER, '..', '..', '..'))
WERK = os.path.join(REPO, 'entwuerfe/evi/zeichnen/erwachsen/werkzeug')
sys.path.insert(0, WERK)
import zusammensetzen as z
spec = importlib.util.spec_from_file_location('spiel_sprites', os.path.join(WERK, 'spiel-sprites.py'))
SS = importlib.util.module_from_spec(spec); spec.loader.exec_module(SS)
MERKMALE = json.load(open(os.path.join(REPO, 'entwuerfe/evi/zeichnen/erwachsen/merkmale.json'), encoding='utf-8'))
TAMAS = [k for k in MERKMALE if not k.startswith('_')]          # Evi zuerst: Nummer = Fassung
ARTEN = ['ohr', 'schwanz', 'krause', 'muster-gesicht']
# Bild im Spiel (ART_ERWACHSEN_*) zu jeder Pose
BILD = {'ruhe': 'BASE', 'gluecklich': 'GLUECKLICH', 'hungrig': 'HUNGRIG', 'traurig': 'TRAURIG', 'muede': 'MUEDE', 'krank': 'KRANK',
        'schmutzig': 'SCHMUTZIG', 'schlafend': 'SCHLAFEND', 'beleidigt': 'BELEIDIGT', 'denken': 'DENKEN', 'drehen': 'DREHEN',
        'fenster': 'FENSTER', 'gaehnen': 'GAEHNEN', 'huepfen': 'HUEPFEN', 'laufen': 'LAUFEN', 'laufen-muede': 'LAUFEN_MUEDE',
        'singen': 'SINGEN', 'staunen': 'STAUNEN'}

def ueber(g, a, lg, la):
    oa = la + a * (1 - la)
    with np.errstate(invalid='ignore', divide='ignore'):
        ng = np.where(oa > 0, (lg * la + g * a * (1 - la)) / oa, g)
    return np.where(la > 0, ng, g).astype(np.float32), np.where(la > 0, oa, a).astype(np.float32)

def verbinden(liste):
    g = np.zeros((z.N, z.N), np.float32); a = np.zeros((z.N, z.N), np.float32)
    for lg, la in liste: g, a = ueber(g, a, lg, la)
    return g, a

def art_von(art, name, muster_name):
    if art == 'schwanz': return 'schwanz'
    if art == 'ohr': return 'ohr'
    if art == 'hals': return 'krause'
    if art == 'm' and muster_name and name == muster_name: return 'muster-gesicht'
    return None

WURZEL = {'erwachsen': os.path.join(REPO, 'entwuerfe/evi/zeichnen/erwachsen'), 'baby': os.path.join(REPO, 'entwuerfe/evi/zeichnen/baby')}
BABY_POSEN = [p for p in BILD if p != 'laufen-muede']          # laufen-muede gibt es nur fuer Erwachsene

def teil_namen(pose, tama, rez, stufe='erwachsen'):
    """Ohr-, Schwanz-, Krause- und Musternamen dieses Tamagotchis fuer die Pose (aus dem Evi-Rezept abgeleitet)."""
    ge, oh, sw, ko, pf, *extra = rez; extra = dict(extra[0]) if extra else {}
    if stufe == 'baby': extra = SS.baby_extra(pose)
    m = MERKMALE[tama]; evi = MERKMALE['Evi']
    ohr = oh.replace(evi['ohr'], m['ohr']) if m['ohr'] else oh
    schwanz = sw.replace(evi['schwanz'], m['schwanz']) if m['schwanz'] else sw
    ansicht = extra.get('ansicht', 'frontal'); hv = extra.get('ansichten', {}).get('hals', ansicht)
    krause = m['krause'] or evi['krause']
    if not os.path.exists(os.path.join(z.W, 'halsschmuck', hv, krause + '.png')): krause = evi['krause']
    muster = m['muster-gesicht'] if (ge is not None and m['muster-gesicht']) else None
    return ohr, schwanz, krause, muster, extra

def rendern(pose, tama, stufe='erwachsen'):
    z.W = WURZEL[stufe]
    rez = SS.REZEPTE[pose]; ge, oh, sw, ko, pf, *_ = rez
    ohr, schwanz, krause, muster, extra = teil_namen(pose, tama, rez, stufe)
    kw = dict(extra)
    if muster: kw['muster_gesicht'] = muster
    ebenen = z.bauen('gesicht-' + ge if ge else None, ohr, schwanz, koerper=ko, pfoten=pf, hals=krause, ebenen=True, **kw)
    return ebenen, muster

def arbeit(auftrag):
    stufe, pose = auftrag
    print(stufe, 'Pose', pose, flush=True)
    evi_e, _ = rendern(pose, 'Evi', stufe)
    voll = {t: rendern(pose, t, stufe) for t in TAMAS[1:]}       # je weiteres Tamagotchi eine Fassung mit all seinen Merkmalen
    # Rahmen wie spiel-sprites: Groesse des alten Bildes, Massstab/Ursprung der fertigen Evi
    z.W = WURZEL[stufe]
    if stufe == 'baby':
        gr = SS.groessen_aus_spiel(); w, h = gr['ART_BABY_' + SS.BABY_ZUSTAND[pose]]
        w0, h0 = gr['ART_BABY_GLUECKLICH']
        gl, _ = rendern('gluecklich', 'Evi', 'baby'); g0, a0 = verbinden([(e[2], e[3]) for e in gl])
        ys, xs = np.nonzero(a0 * 255 > 60); cell0 = max((xs.max() + 1 - xs.min()) / w0, (ys.max() + 1 - ys.min()) / h0)
    else:
        zf = zipfile.ZipFile(SS.ZIP)
        alt = {'ruhe': 'gluecklich', 'laufen-muede': 'laufen'}.get(pose, pose)
        w, h = Image.open(io.BytesIO(zf.read(f'Sprites/04-Erwachsen/{alt}.png'))).size
        g0, a0 = z.bauen('gesicht-neutral', SS.OB, SS.SB); cell0 = z.standard_raster(g0, a0)[0]
    g, a = verbinden([(e[2], e[3]) for e in evi_e])
    ys, xs = np.nonzero(a * 255 > 60); x0, x1, y0, y1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1
    cell = max((x1 - x0) / w, (y1 - y0) / h, cell0); ox = (x0 + x1) / 2 - w * cell / 2; oy = y1 - h * cell
    def sprite(liste):
        gg, aa = verbinden(liste)
        # Etwas groesser rendern: ragt ein Merkmal ueber den Rahmen, wird es in den Rahmen zurueckgeschoben (oben nach unten, rechts nach links)
        gross = z.raster(gg, aa, cell, ox - 40 * cell, oy - 40 * cell, w + 80, h + 40)
        ys0, xs0 = np.nonzero(gross[..., 3] > 0)
        dx = dy = 0
        if len(ys0):
            dy = max(0, 40 - int(ys0.min())); dx = max(0, int(xs0.max()) + 1 - (40 + w)) - max(0, 40 - int(xs0.min()))
        px = z.raster(gg, aa, cell, ox + dx * cell, oy - dy * cell, w, h)
        al = px[..., 3] > 0
        if not al.any(): return (0, 0, 0, 0, b'')
        ys2, xs2 = np.nonzero(al); sx, sy, ex, ey = xs2.min(), ys2.min(), xs2.max() + 1, ys2.max() + 1
        st = np.where(al[sy:ey, sx:ex], np.minimum(14, np.round(px[sy:ey, sx:ex, 0].astype(float) / 255 * 14)), 15).astype(np.uint8).ravel()
        if len(st) % 2: st = np.append(st, 15)
        return (int(sx), int(sy), int(ex - sx), int(ey - sy), bytes((st[i] << 4) | st[i + 1] for i in range(0, len(st), 2)))
    # Plan: Reihenfolge der Ebenen aus der Fassung mit allen Merkmalen (enthaelt auch das Muster)
    plan_quelle = voll[TAMAS[1]][0] if len(TAMAS) > 1 else evi_e
    muster_namen = {t: voll[t][1] for t in voll}
    fest = {(e[0], e[1]): (e[2], e[3]) for e in evi_e}
    ebenen = []; i = 0
    teile = [(e, art_von(e[0], e[1], muster_namen.get(TAMAS[1]))) for e in plan_quelle]
    while i < len(teile):
        (e, art) = teile[i]; j = i
        while j < len(teile) and teile[j][1] == art: j += 1
        gruppe = teile[i:j]
        if art is None:
            liste = [fest[(x[0][0], x[0][1])] for x in gruppe if (x[0][0], x[0][1]) in fest]
            ebenen.append((-1, [sprite(liste)]))
        else:
            fassungen = []
            for t in TAMAS:
                q = evi_e if t == 'Evi' else voll[t][0]
                mn = muster_namen.get(t)
                liste = [(x[2], x[3]) for x in q if art_von(x[0], x[1], mn) == art]
                fassungen.append(sprite(liste) if liste else (0, 0, 0, 0, b''))
            ebenen.append((ARTEN.index(art), fassungen))
        i = j
    return stufe, pose, w, h, ebenen

def hexzeilen(daten):
    return '\n'.join('  ' + ','.join('0x%02x' % b for b in daten[i:i + 24]) + ',' for i in range(0, len(daten), 24))

def main():
    nur = sys.argv[1:]
    stufen = [x for x in ('erwachsen', 'baby') if x in nur] or ['erwachsen', 'baby']
    nur = [x for x in nur if x not in ('erwachsen', 'baby')]
    auftraege = [(st, p) for st in stufen for p in (BILD if st == 'erwachsen' else BABY_POSEN) if not nur or p in nur]
    with Pool(min(4, os.cpu_count() or 1)) as pool: erg = pool.map(arbeit, auftraege)
    out = ['// Kreuzungs-Bilder der erwachsenen Evi (erzeugt von tools/make-kreuzung.py, nicht von Hand aendern).',
           '// Jedes Bild ist in Ebenen zerlegt: feste Ebenen und Merkmal-Ebenen (Ohren, Schwanz, Krause, Gesichtsmuster), je Tamagotchi',
           '// eine Fassung (Nummer wie in merkmale.json: ' + ', '.join(f'{i} {t}' for i, t in enumerate(TAMAS)) + '). 4 Bit je Punkt, 15 = durchsichtig.',
           '#pragma once', '',
           'struct KSprite { uint8_t x, y, w, h; const uint8_t* d; };',
           'struct KEbene { int8_t art; uint8_t anz; const KSprite* v; };   // art: -1 fest, 0 Ohren, 1 Schwanz, 2 Krause, 3 Gesichtsmuster',
           'struct KPose { const Bild* alt; uint8_t w, h, n; const KEbene* e; };',
           f'static const int KREUZ_TAMAS = {len(TAMAS)};   // Fassungen je Merkmal (0 = Evi)', '']
    tab = []
    for stufe, pose, w, h, ebenen in erg:
        pid = BILD[pose] if stufe == 'erwachsen' else 'B_' + SS.BABY_ZUSTAND[pose]; ez = []
        for k, (art, fass) in enumerate(ebenen):
            sp = []
            for v, (x, y, sw, sh, d) in enumerate(fass):
                if d:
                    out.append(f'static const uint8_t KD_{pid}_{k}_{v}[] = {{\n{hexzeilen(d)}\n}};'); dn = f'KD_{pid}_{k}_{v}'
                else: dn = 'nullptr'
                sp.append(f'{{{x}, {y}, {sw}, {sh}, {dn}}}')
            out.append(f'static const KSprite KS_{pid}_{k}[] = {{{", ".join(sp)}}};')
            ez.append(f'{{{art}, {len(fass)}, KS_{pid}_{k}}}')
        out.append(f'static const KEbene KE_{pid}[] = {{{", ".join(ez)}}};')
        tab.append(f'  {{&ART_{"ERWACHSEN" if stufe == "erwachsen" else "BABY"}_{pid.replace("B_", "")}, {w}, {h}, {len(ebenen)}, KE_{pid}}},')
    out.append('static const KPose KREUZ_POSEN[] = {'); out += tab; out.append('};')
    out.append('static const int KREUZ_POSEN_ANZAHL = sizeof(KREUZ_POSEN) / sizeof(KREUZ_POSEN[0]);')
    out.append('// Merkmale der Figuren (Nummer wie BESUCH_NAME) fuer Ohren, Schwanz, Krause, Muster; 255 = hat keine eigenen Zeichnungen (Kind erbt dann vom anderen Elternteil)')
    fig = ['{255, 255, 255, 255}'] * 20
    for i, t in enumerate(TAMAS):
        f = MERKMALE[t]['figur']
        if f is not None: fig[f] = '{' + ', '.join(str(i if MERKMALE[t][a] else 0) if a != 'muster-gesicht' else str(i if MERKMALE[t][a] else 0) for a in ARTEN) + '}'
    out.append('static const uint8_t KREUZ_FIGUR[20][4] = {' + ', '.join(fig) + '};')
    open(os.path.join(REPO, 'software/schritt-10/evi-handy/kreuzung.h'), 'w', encoding='utf-8').write('\n'.join(out) + '\n')
    print('geschrieben:', len(erg), 'Posen')

if __name__ == '__main__': main()
