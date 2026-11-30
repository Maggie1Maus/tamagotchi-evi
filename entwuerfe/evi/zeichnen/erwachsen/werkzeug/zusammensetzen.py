#!/usr/bin/env python3
"""Setzt Evi (und andere Tamagotchis) aus Teilen zusammen. Python-Fassung von zusammensetzen.cs
(gleiche Farben und Schatten), zusaetzlich: Muster, Ohren mit beiden Seiten.
Aufruf als Modul: from zusammensetzen import bauen, pixel
Benoetigt: numpy, scipy, pillow."""
import os, numpy as np
from PIL import Image
from scipy import ndimage as ndi

N = 2048
KEY = {'schwaenze': 'schwanz', 'ohren': 'ohr', 'koepfe': 'kopf', 'koerper': 'koerper', 'halsschmuck': 'hals',
       'gesichter': 'gesicht', 'muster': 'muster', 'pfoten': 'pfoten', 'kopfschmuck': 'kopfschmuck'}
LIN, FELL, KOPF, KRAUSE, INN = 51., 204., 221., 244., 85.
W = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))

def lesen(f, weiss_innen=False):
    with Image.open(f) as quelle:
        bild = quelle.convert('RGBA')
        # Die Bildauftraege fuer Baby und Kind verwenden ein 720er Raster.
        pixelvorlage = bild.size == (720, 720)
        if pixelvorlage:
            bild = bild.resize((N, N), Image.NEAREST)
        a = np.array(bild)
    if pixelvorlage and np.all(a[..., 3] == 255):
        deckend = np.any(a[..., :3] != 255, axis=-1)
        if weiss_innen:
            deckend = ndi.binary_fill_holes(deckend)
        a[~deckend, 3] = 0
    return a[..., :3].mean(-1), a[..., 3]

class Ebene:
    def __init__(s):
        s.g = np.zeros((N, N), np.float32); s.a = np.zeros((N, N), np.float32)
        s.line = np.zeros((N, N), bool); s.shad = np.zeros((N, N), bool); s.cover = np.zeros((N, N), bool)

def dil(m, r): return ndi.maximum_filter(m.astype(np.uint8), size=2 * r + 1) > 0

def bauen_ebene(f, r, farbe, abdeckung=None, zu=None, fell=FELL):
    lum, al = lesen(f); l = Ebene()
    line = (al >= 90) & (lum < 140)
    flood = line.copy()
    for x0, y0, x1, y1 in (zu or []):
        n = max(abs(x1 - x0), abs(y1 - y0))
        for i in range(n + 1):
            x = x0 + (x1 - x0) * i // n; y = y0 + (y1 - y0) * i // n
            flood[max(0, y - 3):y + 4, max(0, x - 3):x + 4] = True
    ld = dil(flood, r)
    lab, n = ndi.label(~ld)
    rand = np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))
    lab[np.isin(lab, rand[rand > 0])] = 0
    ids = [i for i in np.unique(lab) if i > 0]
    size = {i: int((lab == i).sum()) for i in ids}
    order = sorted(ids, key=lambda i: -size[i])
    rank = {i: k for k, i in enumerate(order)}
    for _ in range(r):                         # Regionen bis an die Linie wachsen lassen
        gr = ndi.maximum_filter(lab, size=3)
        lab = np.where(lab == 0, gr, lab)
    g = np.zeros((N, N), np.float32); a = np.zeros((N, N), np.float32)
    fill = np.zeros((N, N), bool)
    for i in ids:
        if size[i] < 40: continue
        c = farbe(rank[i])
        if c < 0: continue
        m = lab == i; g[m] = c; a[m] = 1; fill |= m
    if abdeckung is not None:
        m = (al > 0) & ~(lum < 140) & ~fill
        g[m] = abdeckung; a[m] = 1; fill |= m
    l.shad = fill & (g >= 100)
    dk = (lum < 140) & (al > 0)
    la = al / 255.0
    na = la + a * (1 - la)
    with np.errstate(invalid='ignore', divide='ignore'):
        gl = np.where(na > 0, (LIN * la + g * a * (1 - la)) / na, 0)
    g = np.where(dk, gl, g); a = np.where(dk, na, a)
    l.line = dk; l.g = g.astype(np.float32); l.a = a.astype(np.float32); l.cover = a > 0.5
    return l

def eigen(f, dunkel=34., weiss_innen=False):
    lum, al = lesen(f, weiss_innen=weiss_innen); l = Ebene()
    g = np.where(lum < 70, dunkel, np.round(lum / 17.0) * 17)
    m = al > 0
    l.g = np.where(m, g, 0).astype(np.float32); l.a = (al / 255.0).astype(np.float32); l.cover = al > 128
    return l

def schatten(l, d, amp, s, tip=1.0):
    k = np.where(l.g >= 250, tip, 1.0)
    m = l.shad & (d <= s * 5)
    l.g = np.where(m, np.maximum(110, l.g - amp * k * np.exp(-d / s)), l.g).astype(np.float32)

def dt(m): return ndi.distance_transform_edt(~m).astype(np.float32)
def rand_(l, amp, s): schatten(l, dt(l.line), amp, s, 0.35)

def drauf(g, a, l, spiegeln=False, achse=0):
    L_g, L_a = l.g, l.a
    if spiegeln:
        sx = 2 * achse - np.arange(N); ok = (sx >= 0) & (sx < N); sx = np.clip(sx, 0, N - 1)
        L_g = np.where(ok[None, :], L_g[:, sx], 0); L_a = np.where(ok[None, :], L_a[:, sx], 0)
    oa = L_a + a * (1 - L_a)
    with np.errstate(invalid='ignore', divide='ignore'):
        ng = np.where(oa > 0, (L_g * L_a + g * a * (1 - L_a)) / oa, g)
    return np.where(L_a > 0, ng, g).astype(np.float32), np.where(L_a > 0, oa, a).astype(np.float32)

def bewege(l, dx, dy):
    """Schiebt eine ganze Ebene um dx/dy Pixel (2048er Raster); nach rechts/unten ist positiv."""
    if not dx and not dy: return l
    def sh(m, fill):
        o = np.full_like(m, fill); H, Wd = m.shape
        xs, xe = max(dx, 0), Wd + min(dx, 0); ys, ye = max(dy, 0), H + min(dy, 0)
        o[ys:ye, xs:xe] = m[ys - dy:ye - dy, xs - dx:xe - dx]; return o
    l.g = sh(l.g, 0); l.a = sh(l.a, 0)
    l.line = sh(l.line, False); l.shad = sh(l.shad, False); l.cover = sh(l.cover, False)
    return l

def nur_umriss(f):
    """Ohr-Zeichnung auf den Aussenumriss reduzieren: Innenlinien (z. B. Innenohr) fallen weg, die ganze
    Flaeche innen wird danach wie eine einfache Flaeche gefuellt. Gibt den Pfad einer temporaeren PNG zurueck."""
    import tempfile
    lum, al = lesen(f)
    line = (al >= 90) & (lum < 140)
    sil = ndi.binary_fill_holes(dil(line, 2))                 # Silhouette inkl. Linie
    out = ~sil
    breite = 2 * np.median(ndi.distance_transform_edt(dil(line, 0))[line])     # grobe Strichstaerke
    aussen = line & (ndi.distance_transform_edt(~out) <= max(breite * 1.6, 8))  # nur Linien nahe am Aussenrand
    a = np.where(aussen, 255, 0).astype(np.uint8)
    img = np.dstack([np.zeros_like(a)] * 3 + [a])
    fd, p = tempfile.mkstemp(suffix='.png'); os.close(fd)
    Image.fromarray(img, 'RGBA').save(p); return p

def krause_ausschneiden(kr, koerper_pfad, punkt):
    """Schneidet die Krause im Kopf aus, der im Koerper steckt ((x, y) = Punkt im Kopf): nur Seitenbueschel bleiben (Schnueffeln)."""
    lk, ak = lesen(koerper_pfad)
    lab, _ = ndi.label(~dil((ak >= 90) & (lk < 140), 5))
    kopf_maske = dil(ndi.binary_fill_holes(lab == lab[punkt[1], punkt[0]]), 8)
    innen = ndi.binary_erosion(ndi.binary_fill_holes(lab == lab[punkt[1], punkt[0]]), iterations=45)
    kopf_maske |= dil((ak >= 90) & (lk < 140) & dil(innen, 25), 12)       # Gesichtslinien (Augen, Nase) bleiben frei von der Krause
    kh = lab == lab[punkt[1], punkt[0]]
    yk, xk = np.nonzero(kh)
    for i in range(1, lab.max() + 1):                       # kleine Flaechen im Kopf-Rechteck (z. B. die Nase) gehoeren zum Gesicht
        m = lab == i; n = int(m.sum())
        if 0 < n < 20000 and m[yk.min():yk.max(), xk.min():xk.max()].any() and np.nonzero(m)[1].mean() > xk.min() + 150 and np.nonzero(m)[1].mean() < xk.max() - 150:
            kopf_maske |= dil(m, 10)
    for f in ('g', 'a'): getattr(kr, f)[kopf_maske] = 0
    for f in ('line', 'shad', 'cover'): getattr(kr, f)[kopf_maske] = False
    kinn = np.zeros_like(kopf_maske); kinn[yk.max() - 60:, xk.min() + 90:xk.max() - 90] = True     # unter dem Kinn keine Krause
    for f in ('g', 'a'): getattr(kr, f)[kinn] = 0
    for f in ('line', 'shad', 'cover'): getattr(kr, f)[kinn] = False
    cl, cn = ndi.label(kr.cover)                              # winzige Krause-Reste im Gesicht (z. B. unter der Nase) entfernen
    for i in range(1, cn + 1):
        m = cl == i
        if m.sum() < 2500 and xk.min() < np.nonzero(m)[1].mean() < xk.max():
            for f in ('g', 'a'): getattr(kr, f)[m] = 0
            for f in ('line', 'shad', 'cover'): getattr(kr, f)[m] = False
    return kr

def krause_bauen(pfad):
    """Krause immer weiss; ist die Zeichnung nur ein Umriss, werden die geschlossenen Flaechen weiss gefuellt."""
    lk0, ak0 = lesen(pfad)
    hat = ((ak0 > 0) & (lk0 >= 140)).sum() > 1000
    return bauen_ebene(pfad, 4, (lambda rk: -1.) if hat else (lambda rk: 255.), abdeckung=255.)

def muster_ebene(f):
    e = eigen(f, LIN); return e

def bauen(gesicht, ohr, schwanz, kopf='kopf-rund', koerper='koerper-sitzend', hals='krause-evi',
          muster_koerper=None, muster_gesicht=None, kopfschmuck=None, pfoten=None, ansicht='frontal', fell=FELL, ausgabe=None,
          ansichten=None, schiebe=None, koerper_zu=True, ohr_umriss=False, ohr_vor_koerper=False, hals_hinter_koerper=False, krause_ohne_kopf=None, zubehoer=None, ebenen=False):
    """Alle Angaben sind Dateinamen ohne .png. Gibt (grau, alpha) zurueck, speichert RGBA wenn ausgabe gesetzt."""
    # ansichten: {'koerper': 'seite', 'schwanz': 'seite'} = Teile aus anderer Ansicht als `ansicht`.
    # schiebe: {'kopf': (dx, dy)} schiebt Kopf samt Gesicht, Ohren, Halsschmuck, Kopfschmuck (Posen-Vorgabe,
    #          z. B. beim Laufen); Schluessel 'ohr', 'gesicht', 'hals' schieben zusaetzlich nur dieses Teil.
    ansichten = ansichten or {}; schiebe = schiebe or {}
    P = lambda t, a, n: os.path.join(W, t, ansichten.get(KEY.get(t, t), a), n + '.png')
    kdx, kdy = schiebe.get('kopf', (0, 0))
    mv = lambda l, k: bewege(l, kdx + schiebe.get(k, (0, 0))[0], kdy + schiebe.get(k, (0, 0))[1])
    kopfton = fell + 17
    sw = bauen_ebene(P('schwaenze', ansicht, schwanz), 4, lambda rk: fell if rk != 1 else (255. if ('buschel' in schwanz or 'funke' in schwanz) else fell), fell=fell)
    # kopf=None / ohr=None: Kopf (mit Gesicht) steckt schon im Koerper bzw. es gibt keine Ohren (Schnueffeln)
    ohr_pfad = P('ohren', ansicht, ohr) if ohr else None
    if ohr and (ansichten.get('ohr', ansicht) == 'hinten' or ohr_umriss):   # Rueckansicht: nur Aussenumriss
        ohr_pfad = nur_umriss(ohr_pfad)
    ao = lesen(ohr_pfad)[1] if ohr else np.zeros((N, N), np.float32)
    beide = False
    kp = bauen_ebene(P('koepfe', ansicht, kopf), 6, lambda rk: kopfton if rk == 0 else -1.) if kopf else Ebene()
    kb = bauen_ebene(P('koerper', ansicht, koerper), 5, lambda rk: fell,  # neuer Koerper hat keine Luecke zwischen den Vorderbeinen mehr
                     zu=[(814, 1145, 1096, 1134)] if koerper_zu else None)
    # Krause: immer weiss (255). Ist die Zeichnung nur ein Umriss ohne Fuellung, werden alle geschlossenen Flaechen weiss gefuellt.
    lk0, ak0 = lesen(P('halsschmuck', ansicht, hals))
    krause_hat_fuellung = ((ak0 > 0) & (lk0 >= 140)).sum() > 1000
    kr = bauen_ebene(P('halsschmuck', ansicht, hals), 4, (lambda rk: -1.) if krause_hat_fuellung else (lambda rk: 255.), abdeckung=255.)
    ge = eigen(P('gesichter', ansicht, gesicht), weiss_innen=True) if gesicht else None
    if krause_ohne_kopf: krause_ausschneiden(kr, P('koerper', ansicht, koerper), krause_ohne_kopf)
    ys, xs = np.nonzero(kp.cover if kopf else kb.cover)
    cx, cy, R = (xs.min() + xs.max()) / 2, (ys.min() + ys.max()) / 2, (xs.max() - xs.min()) / 2
    axis = int(round(cx))
    cols = np.nonzero(ao > 60)[1]
    beide = bool(len(cols)) and cols.min() < axis - 60 and cols.max() > axis + 60
    if not ohr: oh = Ebene()
    elif beide:
        oh = bauen_ebene(ohr_pfad, 4, lambda rk: fell, abdeckung=fell)
    else:
        oh = bauen_ebene(ohr_pfad, 4, (lambda rk: fell) if ohr_pfad != P('ohren', ansicht, ohr) else (lambda rk: fell if rk != 1 else INN))
    kp = mv(kp, 'kopf_'); oh = mv(oh, 'ohr'); kr = mv(kr, 'hals'); ge = mv(ge, 'gesicht') if ge else None
    cx += kdx; cy += kdy; axis += kdx
    yy, xx = np.mgrid[0:N, 0:N]
    t = ((xx - cx) + (yy - cy)) / (2 * R)
    kp.g = np.where(kp.shad, kp.g - 16 * t, kp.g).astype(np.float32)
    if kopf: rand_(kp, 24, 30)
    dH = dt(kp.cover) if kopf else np.full((N, N), 4000, np.float32)
    dK, dB = dt(kr.cover), dt(kb.cover)
    rand_(kb, 20, 26); schatten(kb, dH, 28, 55, 1); schatten(kb, dK, 26, 45, 1)
    if ohr: rand_(oh, 20, 24); schatten(oh, dH, 22, 45, 1)
    rand_(sw, 18, 30); schatten(sw, dB, 30, 75, 0.2)
    rand_(kr, 9, 18); schatten(kr, dH, 32, 55, 1)
    kr.g = np.where(kr.line, kr.g, 255).astype(np.float32)      # Krause bleibt weiss, ohne Schattierung
    # Reihenfolge von hinten nach vorn. Endet ein Dateiname auf __vorne oder __hinten,
    # liegt das Teil ganz vorn bzw. ganz hinten, egal was sonst die Regel waere.
    schwanz_vorn = ansichten.get('schwanz', ansicht) == 'hinten'     # Rueckansicht: Schwanz liegt vor dem Koerper
    teile = [] if schwanz_vorn else [('schwanz', schwanz, sw, False)]
    ohr_getrennt = None
    if ohr and beide and ('ohr_rechts' in schiebe or 'ohr_links' in schiebe):     # jedes Ohr einzeln verschieben (z. B. Schnueffeln)
        links, rechts = Ebene(), Ebene()
        for f in ('g', 'a', 'line', 'shad', 'cover'):
            for ziel, seite in ((links, slice(0, axis)), (rechts, slice(axis, N))):
                arr = np.zeros_like(getattr(oh, f)); arr[:, seite] = getattr(oh, f)[:, seite]; setattr(ziel, f, arr)
        ohr_getrennt = (bewege(links, *schiebe.get('ohr_links', (0, 0))), bewege(rechts, *schiebe.get('ohr_rechts', (0, 0))))
    ohren_teile = [] if not ohr else [('ohr', ohr, oh, False)] + ([] if beide else [('ohr', ohr, oh, True)])
    if ohr_getrennt: ohren_teile = [('ohr', ohr, ohr_getrennt[0], False), ('ohr', ohr, ohr_getrennt[1], False)]
    if not ohr_vor_koerper: teile += ohren_teile           # sonst: Ohren liegen ueber dem Koerper, unter dem Kopf (z. B. schlafend)
    if hals_hinter_koerper: teile.append(('hals', hals, kr, False))      # Schnueffeln: Krause ragt hinter dem Koerper hervor
    teile.append(('koerper', koerper, kb, False))
    if ohr_vor_koerper: teile += ohren_teile
    if schwanz_vorn: teile.append(('schwanz', schwanz, sw, False))
    if muster_koerper:
        m = muster_ebene(P('muster', ansicht, muster_koerper)); m.a = m.a * (kb.cover | (kb.a > 0))
        teile.append(('m', muster_koerper, m, False))
    hals_zuerst = ansichten.get('hals', ansicht) == 'hinten' and not hals_hinter_koerper      # Rueckansicht: Krause sitzt hinter dem Kopf
    if hals_zuerst: teile.append(('hals', hals, kr, False))
    if kopf: teile.append(('kopf', kopf, kp, False))
    if muster_gesicht:
        m = mv(muster_ebene(P('muster', ansicht, muster_gesicht)), 'muster'); m.a = m.a * kp.cover
        teile.append(('m', muster_gesicht, m, False))
    if not hals_zuerst and not hals_hinter_koerper: teile.append(('hals', hals, kr, False))
    if kopfschmuck:
        ks = mv(bauen_ebene(P('kopfschmuck', ansicht, kopfschmuck), 4, lambda rk: fell), 'kopfschmuck')
        rand_(ks, 14, 16); schatten(ks, dH, 20, 35, 1)
        teile.append(('kopfschmuck', kopfschmuck, ks, False))
    if ge is not None: teile.append(('gesicht', gesicht, ge, False))
    if pfoten:
        pf = bauen_ebene(P('pfoten', ansicht, pfoten), 4, lambda rk: fell)
        rand_(pf, 16, 20)
        teile.append(('pfoten', pfoten, pf, False))
    for zn in (zubehoer or []):                                  # Zubehoer (Thermometer ...): ganz oben
        zb = bauen_ebene(P('zubehoer', ansicht, zn), 3, lambda rk: 255., fell=fell); rand_(zb, 12, 14)
        teile.append(('zubehoer', zn, zb, False))
    hinten = [t for t in teile if t[1].endswith('__hinten')]
    vorne = [t for t in teile if t[1].endswith('__vorne')]
    mitte = [t for t in teile if t not in hinten and t not in vorne]
    auf = [t for t in mitte if t[1].endswith('__aufkoerper')]      # direkt ueber dem Koerper, unter Kopf und Krause
    mitte = [t for t in mitte if t not in auf]
    i = next(k for k, t in enumerate(mitte) if t[0] == 'koerper') + 1
    mitte = mitte[:i] + auf + mitte[i:]
    g = np.zeros((N, N), np.float32); a = np.zeros((N, N), np.float32)
    if ebenen:     # einzelne Ebenen von hinten nach vorn zurueckgeben (fuer die Kreuzungs-Bilder im Spiel)
        out = []
        for art, name, ebene, spiegeln in hinten + mitte + vorne:
            eg, ea = drauf(np.zeros((N, N), np.float32), np.zeros((N, N), np.float32), ebene, spiegeln, axis)
            out.append((art, name, eg, ea))
        return out
    for _, _, ebene, spiegeln in hinten + mitte + vorne:
        g, a = drauf(g, a, ebene, spiegeln, axis)
    if ausgabe:
        v = np.clip(np.round(g), 0, 255).astype(np.uint8)
        Image.fromarray(np.dstack([v, v, v, np.round(a * 255).astype(np.uint8)]), 'RGBA').save(ausgabe)
    return g, a

def pixel(g, a, box=None, Wd=114, Ht=116):
    """Rechnet auf Evis Pixelraster herunter (wie pixelfassung.cs). box=(minx,miny,maxx,maxy) fuer gleichen Massstab."""
    al = np.round(a * 255)
    if box is None:
        ys, xs = np.nonzero(al > 60); box = (xs.min(), ys.min(), xs.max(), ys.max())
    minx, miny, maxx, maxy = box
    w, h = maxx - minx + 1, maxy - miny + 1
    cell = max(h / (Ht - 2), w / (Wd - 2))
    ox = minx - (Wd * cell - w) / 2.0; oy = maxy + 1 - Ht * cell + cell
    out = np.zeros((Ht, Wd, 4), np.uint8)
    for cy in range(Ht):
        for cx in range(Wd):
            x0, x1 = int(np.floor(ox + cx * cell)), int(np.floor(ox + (cx + 1) * cell))
            y0, y1 = int(np.floor(oy + cy * cell)), int(np.floor(oy + (cy + 1) * cell))
            x1 = max(x1, x0 + 1); y1 = max(y1, y0 + 1)
            tot = (x1 - x0) * (y1 - y0)
            xa, xb, ya, yb = max(x0, 0), min(x1, N), max(y0, 0), min(y1, N)
            if xb <= xa or yb <= ya: continue
            A = al[ya:yb, xa:xb]; G = g[ya:yb, xa:xb]
            op = A >= 128; n_op = op.sum()
            if n_op * 2 < tot: continue
            dark = (op & (G <= 70)).sum()
            if dark * 100 >= tot * 30: v = 51
            elif n_op - dark > 0: v = int(round(G[op & (G > 70)].mean() / 17.0)) * 17
            else: v = 51
            v = min(v, 255); out[cy, cx] = (v, v, v, 255)
    return Image.fromarray(out, 'RGBA')


def raster(g, a, cell, ox, oy, Wd, Ht):
    """Wie pixel(), aber mit vorgegebenem Raster (gleicher Massstab fuer alle Posen)."""
    al = np.round(a * 255)
    out = np.zeros((Ht, Wd, 4), np.uint8)
    for cy in range(Ht):
        for cx in range(Wd):
            x0, x1 = int(np.floor(ox + cx * cell)), int(np.floor(ox + (cx + 1) * cell))
            y0, y1 = int(np.floor(oy + cy * cell)), int(np.floor(oy + (cy + 1) * cell))
            x1 = max(x1, x0 + 1); y1 = max(y1, y0 + 1)
            tot = (x1 - x0) * (y1 - y0)
            xa, xb, ya, yb = max(x0, 0), min(x1, N), max(y0, 0), min(y1, N)
            if xb <= xa or yb <= ya: continue
            A = al[ya:yb, xa:xb]; G = g[ya:yb, xa:xb]
            op = A >= 128; n_op = op.sum()
            if n_op * 2 < tot: continue
            dark = (op & (G <= 70)).sum()
            if dark * 100 >= tot * 30: v = 51
            elif n_op - dark > 0: v = int(round(G[op & (G > 70)].mean() / 17.0)) * 17
            else: v = 51
            v = min(v, 255); out[cy, cx] = (v, v, v, 255)
    return out

def standard_raster(g, a, Wd=114, Ht=116):
    """Cell/Ursprung der normalen Evi (wie pixel())."""
    al = np.round(a * 255); ys, xs = np.nonzero(al > 60)
    minx, miny, maxx, maxy = xs.min(), ys.min(), xs.max(), ys.max()
    w, h = maxx - minx + 1, maxy - miny + 1
    cell = max(h / (Ht - 2), w / (Wd - 2))
    return cell, minx - (Wd * cell - w) / 2.0, maxy + 1 - Ht * cell + cell
