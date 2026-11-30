#!/usr/bin/env python3
"""Baut generator/index.html aus dem, was in den Ordnern liegt.
Aufruf:  python3 bauen.py          (aus dem Ordner generator/ oder von ueberall)
- Durchsucht <stufe>/{koepfe,koerper,ohren,schwaenze,halsschmuck,gesichter,muster}/<ansicht>/*.png
- Faerbt und beschattet jedes Teil wie zusammensetzen.py (gegen den ersten Kopf/Koerper/Halsschmuck als Standard)
- Liest <stufe>/posen/<name>-<haltung>-<ansicht>.txt: Teile, die dort stehen, gehoeren zu diesem Tamagotchi
- Schreibt eine einzige index.html (Bilder eingebettet), per Doppelklick im Browser zu oeffnen."""
import os, sys, io, re, json, base64
import numpy as np
from PIL import Image
HIER = os.path.dirname(os.path.abspath(__file__))
ZEICHNEN = os.path.dirname(HIER)
sys.path.insert(0, os.path.join(ZEICHNEN, 'erwachsen', 'werkzeug'))
import zusammensetzen as z
N = z.N; AUF = 1024                      # Teile werden auf 1024 x 1024 verkleinert eingebettet
ANSICHTEN = ['frontal', 'seite', 'schnueffeln', 'hinten']
# Haltungen: jede Haltung ist ein eigener Eintrag im Generator. 'koerper': Ordner/Teil der Koerper-Auswahl, 'schwanz': Ordner und Endung
# der Schwaenze, 'kopf': Kopf/Ohren/Gesicht/Krause kommen von vorn (frontal), werden um 'schiebe' verschoben.
# 'rang' ueberschreibt die Ebenen-Reihenfolge, 'umriss' = Ohren nur als Umriss, 'haengt'/'gesicht' = Vorgabe fuer die Stimmung.
HALTUNGEN = {
    'sitzend':     dict(ansicht='frontal'),
    'huepfen':     dict(ansicht='frontal', koerper='koerper-huepfen', schwanz_endung='-huepfen', gesicht='gesicht-gluecklich'),
    'laufen':      dict(ansicht='frontal', koerper_ansicht='seite', koerper='koerper-laufen', schwanz_ansicht='seite', schwanz_endung='-laufen',
                        schiebe=(28, 0), gesicht='gesicht-gluecklich'),
    'schlafend':   dict(ansicht='frontal', koerper_ansicht='seite', koerper='koerper-schlafend', schwanz_ansicht='seite', schwanz_endung='-schlafend',
                        rang={'ohr': 3}, haengt=True, gesicht='gesicht-schlafend'),
    'fenster':     dict(ansicht='frontal', koerper_ansicht='hinten', koerper='koerper-sitzend', schwanz_ansicht='hinten', schwanz_endung='',
                        hals_ansicht='hinten', rang={'schwanz': 2.5, 'halsschmuck': 3.5}, umriss=True, ohne_gesicht=True),
    'schnueffeln': dict(ansicht='frontal', koerper_ansicht='schnueffeln', koerper='koerper-schnueffeln', schwanz_ansicht='schnueffeln', schwanz_endung='',
                        hals_ansicht='schnueffeln', ohne_kopf=True, rang={'ohr': 3}, ohne_gesicht=True, krause_punkt=(900, 950)),
}
BABY_AUSRICHTUNG = {
    'laufen': dict(schiebe=(-90, 20)),
    'schlafend': dict(schiebe=(-95, 125)),
    # 45 Pixel nach links und 100 nach unten auf der 720er Baby-Vorlage.
    'schnueffeln': dict(schiebe=(-128, 284), krause_punkt=(890, 1110),
                       ohr_ansicht='schnueffeln', rang={'ohr': 1}),
}
TYPEN = ['koepfe', 'koerper', 'ohren', 'schwaenze', 'halsschmuck', 'kopfschmuck', 'pfoten', 'gesichter', 'muster', 'zubehoer']
SLOT_RANG = {'schwanz': 0, 'ohr': 1, 'koerper': 2, 'muster-koerper': 3, 'kopf': 4, 'muster-gesicht': 5, 'halsschmuck': 6, 'gesicht': 7}

def pngs(ordner):
    if not os.path.isdir(ordner): return []
    return sorted(f[:-4] for f in os.listdir(ordner) if f.lower().endswith('.png'))

def klein(g, a, box=None):
    v = np.clip(np.round(g), 0, 255).astype(np.uint8)
    im = Image.fromarray(np.dstack([v, v, v, np.round(a * 255).astype(np.uint8)]), 'RGBA').resize((AUF, AUF), Image.LANCZOS)
    b = io.BytesIO(); im.save(b, 'PNG', optimize=True)
    return 'data:image/png;base64,' + base64.b64encode(b.getvalue()).decode()

def umriss(a):
    ys, xs = np.nonzero(a * 255 > 60)
    return (int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())) if len(xs) else None

def poseDateien(stufe, ansicht):
    """Tamagotchi-Rezepte aus posen/*.txt: {name: {slot: dateiname}}"""
    r = {}
    ordner = os.path.join(ZEICHNEN, stufe, 'posen')
    if not os.path.isdir(ordner): return r
    for f in sorted(os.listdir(ordner)):
        m = re.match(r'(.+?)-[a-z]+-(frontal|seite|schnueffeln|hinten)\.txt$', f)
        if not m or m.group(2) != ansicht: continue
        rez = {}
        for zeile in open(os.path.join(ordner, f), encoding='utf-8'):
            zeile = zeile.split('#')[0].strip()
            if '=' not in zeile: continue
            k, v = [x.strip() for x in zeile.split('=', 1)]
            mm = re.search(r'([^/\s]+)\.png', v)
            if mm: rez[k] = mm.group(1)
        r[m.group(1).capitalize()] = rez
    return r

def ohne_zusatz(n): return n.split('__')[0]

def bake(stufe, haltung, cfg):
    if stufe == 'baby':
        cfg = {**cfg, **BABY_AUSRICHTUNG.get(haltung, {})}
    ans = cfg['ansicht']
    PF = lambda t, n, v=None: os.path.join(ZEICHNEN, stufe, t, v or ans, n + '.png')
    L = {t: pngs(os.path.join(ZEICHNEN, stufe, t, ans)) for t in TYPEN}
    if not (L['koepfe'] and L['koerper']): return None
    kv = cfg.get('koerper_ansicht'); sv = cfg.get('schwanz_ansicht'); hv = cfg.get('hals_ansicht')
    endung = cfg.get('schwanz_endung')
    if cfg.get('koerper'): L['koerper'] = [cfg['koerper']] if os.path.exists(PF('koerper', cfg['koerper'], kv)) else []
    else: L['koerper'] = [n for n in L['koerper'] if 'huepfen' not in n]
    sw_alle = pngs(os.path.join(ZEICHNEN, stufe, 'schwaenze', sv or ans))
    if endung is None: L['schwaenze'] = [n for n in sw_alle if not re.search(r'-(huepfen|laufen|schlafend)(__|$)', n)]
    elif endung: L['schwaenze'] = [n for n in sw_alle if n.endswith(endung)]
    else: L['schwaenze'] = sw_alle
    if hv: L['halsschmuck'] = pngs(os.path.join(ZEICHNEN, stufe, 'halsschmuck', hv))
    if cfg.get('ohne_gesicht'):
        L['gesichter'] = []
    if stufe != 'baby' or cfg.get('ohne_gesicht'):
        L['zubehoer'] = []
    if not L['koerper']: return None
    schiebe = cfg.get('schiebe', (0, 0)); ohne_kopf = cfg.get('ohne_kopf')
    mv = lambda e: z.bewege(e, *schiebe)
    fell, kopfton = z.FELL, z.FELL + 17
    kopf0 = z.bauen_ebene(PF('koepfe', L['koepfe'][0]), 6, lambda rk: kopfton if rk == 0 else -1.)
    kb0 = z.bauen_ebene(PF('koerper', L['koerper'][0], kv), 5, lambda rk: fell, zu=None if kv else [(814, 1145, 1096, 1134)])
    ys, xs = np.nonzero(kopf0.cover)
    cx, cy, R = (xs.min() + xs.max()) / 2, (ys.min() + ys.max()) / 2, (xs.max() - xs.min()) / 2
    axis = int(round(cx))
    yy, xx = np.mgrid[0:N, 0:N]; tt = ((xx - cx - schiebe[0]) + (yy - cy - schiebe[1])) / (2 * R)
    kopf0 = mv(kopf0)
    dH = np.full((N, N), 4000, np.float32) if ohne_kopf else z.dt(kopf0.cover)
    dB = z.dt(kb0.cover)
    teile = []; boxen = []; kombi = set()
    def add(typ, name, g, a, slot, mitUmriss=True):
        teil = dict(typ=typ, name=ohne_zusatz(name), zustand=bool(re.search(r'-(haengend|gesenkt)(__|$)', name)), datei=name, slot=slot, bild=klein(g, a),
                    schicht='vorne' if name.endswith('__vorne') else ('hinten' if name.endswith('__hinten') else ('aufkoerper' if name.endswith('__aufkoerper') else 'mitte')))
        teile.append(teil)
        if mitUmriss:
            b = umriss(a)
            if b: boxen.append(b)
        print('  ', typ, name, flush=True)
    if not ohne_kopf:
        for n in L['koepfe']:
            kp = mv(z.bauen_ebene(PF('koepfe', n), 6, lambda rk: kopfton if rk == 0 else -1.))
            kp.g = np.where(kp.shad, kp.g - 16 * (tt + 0), kp.g).astype(np.float32); z.rand_(kp, 24, 30)
            add('kopf', n, kp.g, kp.a, 'kopf')
    # Krause zuerst bauen (Schatten des Koerpers braucht ihren Abstand)
    krausen = {}
    for n in L['halsschmuck']:
        kr = z.krause_bauen(PF('halsschmuck', n, hv))
        if cfg.get('krause_punkt'): z.krause_ausschneiden(kr, PF('koerper', L['koerper'][0], kv), cfg['krause_punkt'])
        krausen[n] = mv(kr) if not hv else kr
    dK = z.dt(next(iter(krausen.values())).cover) if krausen else None
    for n in L['koerper']:
        kb = z.bauen_ebene(PF('koerper', n, kv), 5, lambda rk: fell, zu=None if kv else [(814, 1145, 1096, 1134)])
        z.rand_(kb, 20, 26); z.schatten(kb, dH, 28, 55, 1)
        if dK is not None: z.schatten(kb, dK, 26, 45, 1)
        add('koerper', n, kb.g, kb.a, 'koerper')
    for n in L['ohren']:
        ohr_ansicht = cfg.get('ohr_ansicht')
        ausgerichtet = ohr_ansicht and os.path.isfile(PF('ohren', n, ohr_ansicht))
        pfad = PF('ohren', n, ohr_ansicht if ausgerichtet else None)
        if cfg.get('umriss'): pfad = z.nur_umriss(pfad)
        lo, ao = z.lesen(pfad); cols = np.nonzero(ao > 60)[1]
        beide = len(cols) and cols.min() < axis - 60 and cols.max() > axis + 60
        oh = z.bauen_ebene(pfad, 4, (lambda rk: fell) if (beide or cfg.get('umriss')) else (lambda rk: fell if rk != 1 else z.INN), abdeckung=fell if beide else None)
        z.rand_(oh, 20, 24); z.schatten(oh, dH, 22, 45, 1)
        g, a = oh.g, oh.a
        if not beide:
            g0 = np.zeros((N, N), np.float32); a0 = np.zeros((N, N), np.float32)
            g0, a0 = z.drauf(g0, a0, oh); g, a = z.drauf(g0, a0, oh, True, axis)
        oh2 = z.Ebene(); oh2.g, oh2.a = g, a
        if not ausgerichtet:
            mv(oh2)
        add('ohr', n, oh2.g, oh2.a, 'ohr')
    for n in L['schwaenze']:
        sw = z.bauen_ebene(PF('schwaenze', n, sv), 4, lambda rk: fell if rk != 1 else (255. if ('buschel' in n or 'funke' in n) else fell))
        z.rand_(sw, 18, 30); z.schatten(sw, dB, 30, 75, 0.2)
        add('schwanz', n, sw.g, sw.a, 'schwanz')
    for n, kr in krausen.items():
        z.rand_(kr, 9, 18); z.schatten(kr, dH, 32, 55, 1)
        kr.g = np.where(kr.line, kr.g, 255).astype(np.float32)        # Krause ist immer weiss
        add('halsschmuck', n, kr.g, kr.a, 'halsschmuck')
    if not cfg.get('ohne_kopf') and ans == 'frontal':
        for n in L['pfoten']:
            pf = z.bauen_ebene(PF('pfoten', n), 4, lambda rk: fell)
            z.rand_(pf, 16, 20); add('pfoten', n, pf.g, pf.a, 'pfoten')
        for n in L['kopfschmuck']:
            ks = mv(z.bauen_ebene(PF('kopfschmuck', n), 4, lambda rk: fell))
            z.rand_(ks, 14, 16); z.schatten(ks, dH, 20, 35, 1)
            add('kopfschmuck', n, ks.g, ks.a, 'kopfschmuck')
    nur_sitzend = haltung == 'sitzend'
    for n in ([] if ohne_kopf and False else L['muster']):
        m = z.eigen(PF('muster', n), z.LIN)
        gesicht, koerper = 'gesicht' in n, 'koerper' in n
        if gesicht and not ohne_kopf and not cfg.get('ohne_gesicht'):
            m = mv(m); m.a = m.a * kopf0.cover; add('muster', n, m.g, m.a, 'muster-gesicht', mitUmriss=False)
        elif koerper and nur_sitzend:
            m.a = m.a * (kb0.cover | (kb0.a > 0)); add('muster', n, m.g, m.a, 'muster-koerper', mitUmriss=False)
        elif nur_sitzend and not gesicht:   # Muster ueber Kopf und Koerper: zwei Ebenen, damit der Kopf die Koerperflecken nicht verdeckt
            kombi.add(n)
            a1 = m.a * (kb0.cover | (kb0.a > 0)); add('muster', n, m.g, a1, 'muster-koerper', mitUmriss=False)
            a2 = m.a * kopf0.cover; add('muster', n, m.g, a2, 'muster-gesicht', mitUmriss=False)
    for n in L['gesichter']:
        ge = mv(z.eigen(PF('gesichter', n), weiss_innen=True))
        add('gesicht', n, ge.g, ge.a, 'gesicht', mitUmriss=False)
    for n in L['zubehoer']:
        zb = mv(z.bauen_ebene(PF('zubehoer', n), 2, lambda rk: 255.))
        add('zubehoer', n, zb.g, zb.a, 'zubehoer', mitUmriss=False)
    box = [min(b[0] for b in boxen), min(b[1] for b in boxen), max(b[2] for b in boxen), max(b[3] for b in boxen)]
    # Tamagotchi-Rezepte: aus der sitzenden Frontalpose, auf diese Haltung uebertragen
    rez_alle = poseDateien(stufe, 'frontal'); tam = {}
    namen = {t['slot']: [x['datei'] for x in teile if x['slot'] == t['slot']] for t in teile}
    for tn, rez in rez_alle.items():
        r = dict(rez)
        if 'schwanz' in r and L['schwaenze']:
            basis = ohne_zusatz(r['schwanz']); wunsch = basis + (endung or '')
            cand = [x for x in namen.get('schwanz', [])]
            treffer = [c for c in cand if ohne_zusatz(c) == wunsch]
            b = basis
            while not treffer and '-' in b:
                b = b.rsplit('-', 1)[0]; treffer = [c for c in cand if ohne_zusatz(c) == b + (endung or '')]
            r['schwanz'] = treffer[0] if treffer else (cand[0] if cand else '')
        if cfg.get('koerper'): r['koerper'] = L['koerper'][0]
        if stufe == 'baby' and cfg.get('gesicht') in L['gesichter']:
            r['gesicht'] = cfg['gesicht']
        if 'halsschmuck' in r and r['halsschmuck'] not in namen.get('halsschmuck', []): r['halsschmuck'] = (namen.get('halsschmuck') or [''])[0]
        if 'halsschmuck' not in r and hv and namen.get('halsschmuck'): r['halsschmuck'] = namen['halsschmuck'][0]
        if not nur_sitzend: r.pop('muster-koerper', None)
        if ohne_kopf: r.pop('kopf', None)
        if ohne_kopf or cfg.get('ohne_gesicht'): r.pop('muster-gesicht', None)
        tam[tn] = r
    return dict(teile=teile, box=box, achse=axis, kombi=sorted(kombi), tamagotchis=tam,
                rang=cfg.get('rang', {}), haengt=bool(cfg.get('haengt')), gesicht=cfg.get('gesicht', ''), ohneGesicht=bool(cfg.get('ohne_gesicht')))

def main():
    daten = {}
    for stufe in sorted(os.listdir(ZEICHNEN)):
        if not os.path.isdir(os.path.join(ZEICHNEN, stufe, 'koepfe')): continue
        for haltung, cfg in HALTUNGEN.items():
            print(stufe, haltung, flush=True)
            b = bake(stufe, haltung, cfg)
            if not b: continue
            if haltung == 'sitzend':
                for rez in b['tamagotchis'].values():       # Muster ueber Kopf und Koerper gilt fuer beide Plaetze
                    if rez.get('muster-koerper') in b['kombi']: rez['muster-gesicht'] = rez['muster-koerper']
            daten.setdefault(stufe, {})[haltung] = b
    vorlage = open(os.path.join(HIER, 'vorlage.html'), encoding='utf-8').read()
    seite = vorlage.replace('/*DATEN*/null', json.dumps(daten, ensure_ascii=False))
    out = os.path.join(HIER, 'index.html')
    open(out, 'w', encoding='utf-8').write(seite)
    print('geschrieben:', out, round(len(seite) / 1e6, 1), 'MB')

if __name__ == '__main__': main()
