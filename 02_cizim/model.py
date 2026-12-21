"""Aşk Postası (Sending Love) — Sevgililer Günü DIY Kaideli Masaüstü Dekoru (Tur 3).

Koordinatlar mm; x sağa, y AŞAĞI; orijin: kemer tepesi x-ortası (0, 0).
Katman k: z = (k-1)·t … k·t. Yatay kaide: K2 (y_ust=190.0), K1 (y_ust=193.0).
"""
import math
import os
import sys

from shapely import affinity
from shapely.geometry import LineString, MultiPolygon, Point, Polygon, box
from shapely.ops import unary_union

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LAZERKIT_DIR = os.environ.get(
    'LAZERKIT',
    '/home/antigravity/.gemini/skills/tasarim-asistani/scripts',
)
sys.path.insert(0, LAZERKIT_DIR)

from lazerkit import yigin  # noqa: E402
from lazerkit.geom import rrect, yay, yazi_poligon  # noqa: E402
from lazerkit.motifler import bezier  # noqa: E402

DEJAVU_BOLD = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'

P = {
    'W': 175.0,
    'H': 190.0,
    't': 3.0,
    'cerceve_gen': 6.5,
    'alt_kose_r': 8.5,
    'kazima_gen': 0.8,
    'min_detay': 1.0,
    # Kaide (çift katlı oval, tek yuva)
    'kaide_gen': 205.0,
    'kaide_der': 62.0,
    'kaide_alt_ek': 4.0,
    'dil_x': 44.0,
    'dil_gen': 26.0,
    'yuva_bosluk': 0.12,
    # Zarf V-kapağı
    'zarf_y_kenar': 108.0,
    'zarf_y_uc': 140.0,
    'zarf_kapak_gen': 7.5,
    # Yazı
    'yazi': 'SENDING LOVE',
    'yazi_yuk': 18.0,
    'yazi_y_merkez': 166.0,
    'yazi_kalinlastir': 0.25,
    'harf_bosluk': 1.6,
    'kelime_bosluk': 6.0,
}


# --------------------------------------------------------------------------- yardımcılar
def _kalp(cx, cy, olcek=1.0, aci=0.0):
    """Dolgun, küt uçlu parametrik kalp poligonu."""
    pts = []
    for i in range(64):
        th = 2 * math.pi * i / 64.0
        x = 16.0 * (math.sin(th) ** 3)
        y = -(12.5 * math.cos(th) - 4.8 * math.cos(2 * th) - 1.8 * math.cos(3 * th) - 0.8 * math.cos(4 * th))
        pts.append((x * 0.32 * olcek, y * 0.31 * olcek))
    g = Polygon(pts).buffer(0.35 * olcek, join_style='round').buffer(-0.15 * olcek, join_style='round')
    if aci:
        g = affinity.rotate(g, aci, origin=(0, 0))
    return affinity.translate(g, cx, cy)


def _bulut(daireler):
    """Üst üste binen dairelerden deliksiz, pofuduk tek parça bulut poligonu."""
    parcalar = [Point(cx, cy).buffer(r, quad_segs=24) for cx, cy, r in daireler]
    g = unary_union(parcalar).buffer(0.6).buffer(-0.6)
    if isinstance(g, Polygon) and g.interiors:
        g = Polygon(g.exterior)
    return g.buffer(0)


def _yildiz4(cx, cy, r_dis, r_ic):
    """Zarif içbükey 4 köşeli parıltı yıldızı (gravür için)."""
    pts = []
    for i in range(8):
        a = math.radians(45 * i - 90)
        r = r_dis if i % 2 == 0 else r_ic
        pts.append((cx + math.cos(a) * r, cy + math.sin(a) * r))
    return Polygon(pts)


def _kesik_cizgi(p0, p1, adim=4.5, cizgi_boy=2.4):
    """p0 -> p1 boyunca kesik LineString listesi."""
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]
    L = math.hypot(dx, dy)
    if L < 1e-3:
        return []
    ux, uy = dx / L, dy / L
    out = []
    s = 2.0
    while s + cizgi_boy <= L - 1.5:
        out.append(LineString([
            (p0[0] + ux * s, p0[1] + uy * s),
            (p0[0] + ux * (s + cizgi_boy), p0[1] + uy * (s + cizgi_boy)),
        ]))
        s += adim
    return out


def _fiyonk_parca(cx, cy):
    """Bézier loblu kurdele fiyonk: (poligon, ic_kivrim_cizgileri)."""
    ust = bezier((0, -0.5), (-4.0, -5.0), (-9.5, -4.5), (-9.5, 0.0), n=16)
    alt = bezier((-9.5, 0.0), (-9.5, 4.5), (-4.0, 4.5), (0, 0.6), n=16)
    lob_l = Polygon(ust + alt[1:]).buffer(0.35)
    lob_r = affinity.scale(lob_l, -1, 1, origin=(0, 0))
    dugum = rrect(-2.3, -2.1, 2.3, 2.1, 1.0)
    poly = unary_union([lob_l, lob_r, dugum]).buffer(0)
    poly = affinity.rotate(poly, -12, origin=(0, 0))
    poly = affinity.translate(poly, cx, cy)

    kivrim_l = LineString(bezier((-2.5, -0.2), (-4.5, -0.9), (-6.0, -0.6), (-7.2, 0.2), n=12))
    kivrim_r = LineString(bezier((2.5, -0.2), (4.5, -0.9), (6.0, -0.6), (7.2, 0.2), n=12))
    dugum_ic = dugum.exterior
    eng = [
        affinity.translate(affinity.rotate(poly_i, -12, origin=(0, 0)), cx, cy)
        for poly_i in (kivrim_l, kivrim_r, dugum_ic)
    ]
    return poly, eng


def _papyon_parca(cx, cy):
    """Küçük kurdele papyon: (poligon, eng_listesi)."""
    ust = bezier((0, -0.3), (-3.0, -3.5), (-6.5, -3.0), (-6.5, 0.0), n=14)
    alt = bezier((-6.5, 0.0), (-6.5, 3.0), (-3.0, 3.2), (0, 0.4), n=14)
    lob_l = Polygon(ust + alt[1:]).buffer(0.25)
    lob_r = affinity.scale(lob_l, -1, 1, origin=(0, 0))
    dugum = rrect(-1.5, -1.4, 1.5, 1.4, 0.7)
    poly = unary_union([lob_l, lob_r, dugum]).buffer(0)
    poly = affinity.translate(poly, cx, cy)
    kg = P['kazima_gen'] / 2.0
    eng = [
        poly.exterior.buffer(kg * 0.85),
        affinity.translate(dugum.exterior, cx, cy).buffer(kg * 0.75),
    ]
    return poly, eng


def _ayicik_tek(cx, cy, fiyonk=False, papyon=False):
    """Sevimli oturan ayıcık (yakın çift, kafa eğimi, kol/gövde ayrımı, yumuşak tepe tüyü): (gövde, eng)."""
    yon = 1 if fiyonk else -1
    egim = 5.0 * yon

    # Kafa + kulaklar + yanak tüyü + sağ ayıcıkta yumuşak çift tutam tepe tüyü
    kafa_lokal = affinity.scale(Point(0, 0).buffer(1, quad_segs=32), 22.0, 19.5)
    tuy_l = affinity.rotate(affinity.scale(Point(0, 0).buffer(1, quad_segs=16), 3.0, 1.8), -25, origin=(0, 0))
    tuy_l = affinity.translate(tuy_l, -21.0, 3.5)
    tuy_r = affinity.scale(tuy_l, -1, 1, origin=(0, 0))
    kulak_l = Point(-15.5, -14.8).buffer(6.8, quad_segs=24)
    kulak_r = Point(15.5, -14.8).buffer(6.8, quad_segs=24)
    tepe_tuy = []
    if papyon:
        t1 = affinity.rotate(affinity.scale(Point(0, 0).buffer(1, quad_segs=16), 2.8, 2.2), 25, origin=(0, 0))
        t2 = affinity.rotate(affinity.scale(Point(0, 0).buffer(1, quad_segs=16), 2.4, 1.9), -20, origin=(0, 0))
        tepe_tuy = [affinity.translate(t1, -1.5, -19.8), affinity.translate(t2, 2.2, -19.5)]

    kafa_grup = unary_union([kafa_lokal, kulak_l, kulak_r, tuy_l, tuy_r] + tepe_tuy)
    kafa_grup = affinity.translate(affinity.rotate(kafa_grup, egim, origin=(0, 0)), cx, cy)

    # Gövde + dış kuyruk + dış oval ayak + mektuba uzanan kollar
    govde = affinity.scale(Point(0, 0).buffer(1, quad_segs=32), 18.0, 19.5)
    govde = affinity.translate(govde, cx, cy + 29.5)
    kuyruk = Point(cx - 18.2 * yon, cy + 37.5).buffer(4.0, quad_segs=16)

    # Dış ayak (L3'te taban desteği olarak kalır; L4_ayaklar ayrı katman olarak üstüne oturur)
    ayak_dis = affinity.rotate(affinity.scale(Point(0, 0).buffer(1, quad_segs=24), 8.0, 10.2), -22 * yon, origin=(0, 0))
    ayak_dis = affinity.translate(ayak_dis, cx - 12.2 * yon, cy + 42.5)
    # İç diz/bacak gövdeye gömülü, mektup köşesinden taşmaz
    ayak_ic = affinity.scale(Point(0, 0).buffer(1, quad_segs=20), 6.2, 7.5)
    ayak_ic = affinity.translate(ayak_ic, cx + 6.0 * yon, cy + 39.5)

    # Kollar (omuzdan mektubun yan kenarına kadar kavisli uzanan kol)
    kol_ic = affinity.rotate(affinity.scale(Point(0, 0).buffer(1, quad_segs=24), 11.5, 5.0), -12 * yon, origin=(0, 0))
    kol_ic = affinity.translate(kol_ic, cx + 10.5 * yon, cy + 28.0)
    kol_dis = affinity.rotate(affinity.scale(Point(0, 0).buffer(1, quad_segs=24), 5.8, 10.0), 18 * yon, origin=(0, 0))
    kol_dis = affinity.translate(kol_dis, cx - 15.2 * yon, cy + 27.5)

    parcalar = [kafa_grup, govde, kuyruk, ayak_dis, ayak_ic, kol_ic, kol_dis]

    eng = []
    kg = P['kazima_gen'] / 2.0

    def _kafa_t(g_):
        return affinity.translate(affinity.rotate(g_, egim, origin=(0, 0)), cx, cy)

    # İç kulak halkaları + kafa-gövde ayrım yayı
    eng.append(_kafa_t(Point(-15.5, -14.8).buffer(3.6, quad_segs=20).exterior.buffer(kg * 0.85)))
    eng.append(_kafa_t(Point(15.5, -14.8).buffer(3.6, quad_segs=20).exterior.buffer(kg * 0.85)))
    eng.append(_kafa_t(kafa_lokal.exterior.intersection(box(-18, 9, 18, 22)).buffer(kg * 0.9)))

    # Alın dikişi (0.48 mm)
    for dy in (-15.5, -11.0, -6.5):
        eng.append(_kafa_t(LineString([(0, dy), (0, dy + 2.3)]).buffer(0.24)))

    # Gözler (büyüyen burun elipsiyle uyumlu olarak hafif yukarı ve dışa alındı) + kirpik
    for sx in (-1, 1):
        gx, gy = sx * 9.6, -0.2
        goz = affinity.translate(affinity.scale(Point(0, 0).buffer(1, quad_segs=20), 2.3, 2.7), gx, gy)
        parlama = Point(gx + 0.7, gy - 0.9).buffer(0.75, quad_segs=12)
        eng.append(_kafa_t(goz.difference(parlama)))
        if fiyonk:
            eng.append(_kafa_t(LineString([(gx + sx * 1.8, gy - 1.6), (gx + sx * 3.8, gy - 3.0)]).buffer(0.32)))
            eng.append(_kafa_t(LineString([(gx + sx * 2.1, gy - 0.3), (gx + sx * 4.0, gy - 1.0)]).buffer(0.32)))

    # Yanak allık çizgileri
    for sx in (-1, 1):
        for k_i in (-1.4, 0.0, 1.4):
            bx_c = sx * 14.2 + k_i
            eng.append(_kafa_t(LineString([(bx_c - 0.7, 5.8), (bx_c + 0.7, 3.8)]).buffer(0.22)))

    # Büyütülmüş burun elipsi (9.4 x 6.8 mm) -> ayrı katman (L4_burunlar) olarak döndürülür
    burun_bolge = _kafa_t(affinity.translate(affinity.scale(Point(0, 0).buffer(1, quad_segs=24), 9.4, 6.8), 0, 6.8))
    burun = affinity.translate(affinity.scale(Point(0, 0).buffer(1, quad_segs=20), 3.2, 2.1), 0, 4.5)
    burun_eng = [
        _kafa_t(burun),
        _kafa_t(LineString([(0, 6.6), (0, 9.0)]).buffer(0.34)),
        _kafa_t(LineString(yay(-2.5, 8.7, 2.5, 15, 165, 12)).buffer(0.34)),
        _kafa_t(LineString(yay(2.5, 8.7, 2.5, 15, 165, 12)).buffer(0.34)),
    ]

    # Kol, gövde ve kuyruk ayrım gravürleri (Bézier konturlar)
    kol_ciz = LineString(bezier(
        (cx - 10.5 * yon, cy + 20.5),
        (cx - 11.5 * yon, cy + 27.0),
        (cx - 11.5 * yon, cy + 33.5),
        (cx - 15.0 * yon, cy + 36.5),
        n=16,
    )).buffer(0.28)
    ic_kol_ciz = LineString(bezier(
        (cx + 5.0 * yon, cy + 22.0),
        (cx + 8.0 * yon, cy + 23.0),
        (cx + 12.0 * yon, cy + 23.5),
        (cx + 15.0 * yon, cy + 24.0),
        n=12,
    )).buffer(0.28)
    kuyruk_ciz = LineString(yay(cx - 18.2 * yon, cy + 37.5, 3.6, 0, 360, 20)).intersection(govde).buffer(0.28)
    eng += [kol_ciz, ic_kol_ciz, kuyruk_ciz]

    # Ayrı katman (L4_ayaklar) için ayak geometrisi ve açılı pati parmak gravürleri
    px_c, py_c, aci_p = cx - 12.2 * yon, cy + 42.5, -22 * yon
    ayak_eng = []
    taban_c = affinity.translate(affinity.rotate(affinity.scale(Point(0, 0).buffer(1, quad_segs=20), 5.8, 7.8), aci_p, origin=(0, 0)), px_c, py_c)
    ayak_eng.append(taban_c.exterior.buffer(0.3))
    yastik = affinity.translate(affinity.rotate(Point(0, 1.8).buffer(2.3, quad_segs=16), aci_p, origin=(0, 0)), px_c, py_c)
    ayak_eng.append(yastik.exterior.buffer(0.32))
    for tx in (-2.5, 0.0, 2.5):
        parmak_lokal = Point(tx, -2.5 - (0.7 if tx == 0 else 0)).buffer(0.95, quad_segs=12)
        parmak = affinity.translate(affinity.rotate(parmak_lokal, aci_p, origin=(0, 0)), px_c, py_c)
        ayak_eng.append(parmak.exterior.buffer(0.28))

    # Kulak fiyonku (sol ayıcık)
    if fiyonk:
        fx, fy = cx - 12.5, cy - 16.5
        fiyonk_poly, f_eng = _fiyonk_parca(fx, fy)
        parcalar.append(fiyonk_poly)
        eng = [e.difference(fiyonk_poly.buffer(0.45)) for e in eng]
        eng.append(fiyonk_poly.exterior.buffer(kg * 0.9))
        eng += [fe.buffer(0.3) for fe in f_eng]

    # Papyon (sağ ayıcık)
    if papyon:
        px, py = cx - 0.5, cy + 18.8
        pap_poly, pap_eng = _papyon_parca(px, py)
        parcalar.append(pap_poly)
        eng = [e.difference(pap_poly.buffer(0.4)) for e in eng]
        eng += pap_eng

    tam_govde = unary_union(parcalar).buffer(0.4).buffer(-0.4)
    return tam_govde, eng, ayak_dis, ayak_eng, burun_bolge, burun_eng


def _tirtikli_pul(cx, cy, w, h, dis_r=0.9):
    """Tırtıklı kenarlı gerçek posta pulu dış konturu."""
    pul = box(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2)
    centikler = []
    for x in [cx - w / 2 + 2.0 + i * 2.5 for i in range(int((w - 2) / 2.5))]:
        centikler.append(Point(x, cy - h / 2).buffer(dis_r, quad_segs=10))
        centikler.append(Point(x, cy + h / 2).buffer(dis_r, quad_segs=10))
    for y in [cy - h / 2 + 2.0 + i * 2.5 for i in range(int((h - 2) / 2.5))]:
        centikler.append(Point(cx - w / 2, y).buffer(dis_r, quad_segs=10))
        centikler.append(Point(cx + w / 2, y).buffer(dis_r, quad_segs=10))
    return pul.difference(unary_union(centikler))


# --------------------------------------------------------------------------- model
def kur(p=P):
    parts = {}
    t = p['t']
    W, H = p['W'], p['H']
    R = W / 2.0
    kg = p['kazima_gen'] / 2.0

    # ---- Kemer dış konturu ----
    ust_daire = Point(0, R).buffer(R, quad_segs=64)
    alt_kutu = rrect(-R, R - 2.0, R, H, p['alt_kose_r'], ust=False)
    kemer_dis = unary_union([ust_daire.intersection(box(-R - 1, -1, R + 1, R + 1)), alt_kutu]).buffer(0)

    # ---- L1_arka_plaka (katman 1, kaideye geçme dilli) ----
    dil_boy = 2 * t
    dil_l = box(-p['dil_x'] - p['dil_gen'] / 2, H - 0.5, -p['dil_x'] + p['dil_gen'] / 2, H + dil_boy)
    dil_r = box(p['dil_x'] - p['dil_gen'] / 2, H - 0.5, p['dil_x'] + p['dil_gen'] / 2, H + dil_boy)
    l1_geom = unary_union([kemer_dis, dil_l, dil_r]).buffer(0)

    # ---- L3_ayiciklar geometrisi önce kurulur ki L2_cerceve_ve_bulut baş/omuz arkasını %100 desteklesin ----
    ayi_l, eng_l, ayak_l, ayak_eng_l, burun_l, burun_eng_l = _ayicik_tek(-24.8, 57.5, fiyonk=True)
    ayi_r, eng_r, ayak_r, ayak_eng_r, burun_r, burun_eng_r = _ayicik_tek(24.8, 57.5, papyon=True)
    ayicik_kopru = box(-15.0, 77.0, 15.0, 96.0)
    ayiciklar_geom = unary_union([ayi_l, ayi_r, ayicik_kopru]).buffer(0)
    ayaklar_geom = unary_union([ayak_l, ayak_r])
    ayaklar_eng = ayak_eng_l + ayak_eng_r
    burunlar_geom = unary_union([burun_l, burun_r])
    burunlar_eng = burun_eng_l + burun_eng_r

    # ---- L2_cerceve_ve_bulut (katman 2): çerçeve + V-kapak + bulutlar + 4 yan kalp + ayıcık destek tabanı ----
    kemer_ic = kemer_dis.buffer(-p['cerceve_gen'], join_style='round')
    cerceve = kemer_dis.difference(kemer_ic)

    vx_kenar = R - p['cerceve_gen'] + 2.0
    v_yol = LineString([(-vx_kenar, p['zarf_y_kenar']), (0, p['zarf_y_uc']), (vx_kenar, p['zarf_y_kenar'])])
    v_kapak = v_yol.buffer(p['zarf_kapak_gen'] / 2, cap_style='flat', join_style='round').intersection(kemer_dis)
    v_dikis = _kesik_cizgi((-vx_kenar + 3, p['zarf_y_kenar'] + 1.2), (-1.5, p['zarf_y_uc'] - 0.6))
    v_dikis += _kesik_cizgi((1.5, p['zarf_y_uc'] - 0.6), (vx_kenar - 3, p['zarf_y_kenar'] + 1.2))

    # Pofuduk alt kenarlı yan bulutlar ve üst sağ bulut
    bulut_sol = _bulut([(-78, 72, 8.5), (-67, 69, 10.0), (-57, 74, 7.5), (-68, 78, 8.5), (-78, 78, 7.5)])
    bulut_sag = _bulut([(57, 74, 7.5), (67, 69, 10.0), (78, 72, 8.5), (68, 78, 8.5), (78, 78, 7.5)])
    bulut_ust = _bulut([(17, 15, 5.8), (27, 12, 7.2), (37, 15, 6.2), (26, 17, 6.5)])

    # Alt bulut: V-kapağın üstünde daha yüksek, temiz gölge boşluklu tek Polygon
    bulut_alt = _bulut([
        (-56, 104, 11.5), (-42, 97, 14.0), (-22, 92, 15.5), (0, 91, 16.0),
        (22, 92, 15.5), (42, 97, 14.0), (56, 104, 11.5),
        (-48, 111, 11.5), (-28, 110, 11.5), (-10, 111, 11.5), (10, 111, 11.5), (28, 110, 11.5), (48, 111, 11.5),
        (0, 104, 13.0),
    ])
    v_ust_alan = Polygon([(-vx_kenar - 5, 0), (vx_kenar + 5, 0), (vx_kenar, p['zarf_y_kenar'] + 2.5),
                          (0, p['zarf_y_uc'] - 16.0), (-vx_kenar, p['zarf_y_kenar'] + 2.5)])
    bulut_alt = bulut_alt.intersection(v_ust_alan).buffer(0)
    if bulut_alt.interiors:
        bulut_alt = Polygon(bulut_alt.exterior)
    assert isinstance(bulut_alt, Polygon) and not bulut_alt.interiors, 'bulut_alt deliksiz tek Polygon olmalı!'

    kalpler_yan = [
        _kalp(-63.5, 49.0, olcek=1.45, aci=-14),
        _kalp(-74.0, 95.0, olcek=1.45, aci=10),
        _kalp(63.5, 49.0, olcek=1.45, aci=14),
        _kalp(73.5, 95.0, olcek=1.55, aci=-10),
    ]
    kalpler_yan = [k_.intersection(kemer_dis.buffer(-1.0)) for k_ in kalpler_yan]

    l2_geom = unary_union([cerceve, v_kapak, bulut_sol, bulut_sag, bulut_ust, bulut_alt, ayiciklar_geom] + kalpler_yan).intersection(kemer_dis).buffer(0)

    # Bulut ve kalpler çerçevenin İÇ konturu ve V-kapak konturu boyunca kesilir (çerçeve kesintisiz kalır)
    l2_eng = [d.buffer(kg * 0.8) for d in v_dikis]
    bulut_ve_kalp = unary_union([bulut_sol, bulut_sag, bulut_ust, bulut_alt] + kalpler_yan)
    cerceve_ic_sinir = kemer_ic.exterior.intersection(bulut_ve_kalp.buffer(0.4))
    if not cerceve_ic_sinir.is_empty:
        l2_eng.append(cerceve_ic_sinir.buffer(kg))
    v_kapak_sinir = v_kapak.exterior.intersection(bulut_alt.buffer(0.4)).difference(cerceve.buffer(0.2))
    if not v_kapak_sinir.is_empty:
        l2_eng.append(v_kapak_sinir.buffer(kg))

    # ---- L2_yazi ("SENDING LOVE", DejaVuSans-Bold ile geniş D/O delikleri ve eşit G yüksekliği!) ----
    ic_gen = W - 2 * p['cerceve_gen'] - 12.0
    def harf_poly(ch, f):
        g_ = yazi_poligon(ch, p['yazi_yuk'], (0, 0), font=DEJAVU_BOLD)
        g_ = affinity.scale(g_, f * 0.88, f, origin=(0, 0))
        return g_.buffer(p['yazi_kalinlastir'], quad_segs=8) if p['yazi_kalinlastir'] else g_

    hb = p['harf_bosluk']
    kelimeler = p['yazi'].split(' ')
    f = 1.0
    for _ in range(4):
        genis = sum(harf_poly(ch, f).bounds[2] - harf_poly(ch, f).bounds[0] for w_ in kelimeler for ch in w_)
        n_ara = sum(len(w_) - 1 for w_ in kelimeler)
        toplam = genis + n_ara * hb + (len(kelimeler) - 1) * p['kelime_bosluk'] * f
        if toplam <= ic_gen:
            break
        f *= (ic_gen - n_ara * hb) / (toplam - n_ara * hb)

    harfler, x_cur = [], 0.0
    for i, w_ in enumerate(kelimeler):
        if i:
            x_cur += p['kelime_bosluk'] * f
        for j, ch in enumerate(w_):
            g_ = harf_poly(ch, f)
            g_ = affinity.translate(g_, x_cur - g_.bounds[0], 0)
            harfler.append(g_)
            x_cur = g_.bounds[2] + (hb if j < len(w_) - 1 else 0)

    yazi_geom = unary_union(harfler)
    mnx, mny, mxx, mxy = yazi_geom.bounds
    yazi_geom = affinity.translate(yazi_geom, -(mnx + mxx) / 2, p['yazi_y_merkez'] - (mny + mxy) / 2)
    n_harf = len([c for c in p['yazi'] if c != ' '])
    delik_genislikleri = [
        Polygon(r).bounds[2] - Polygon(r).bounds[0]
        for h_ in getattr(yazi_geom, 'geoms', [yazi_geom])
        for r in h_.interiors
    ]
    assert len(delik_genislikleri) >= 2 and min(delik_genislikleri) >= 2.5, f'D/O delikleri dar: {delik_genislikleri}'

    # ---- L1 gravürleri ----
    yildizlar = [
        _yildiz4(-31.0, 21.0, 5.2, 1.5),
        _yildiz4(-4.0, 16.5, 4.2, 1.2),
        _yildiz4(46.0, 30.0, 3.8, 1.1),
    ]
    # Yorum 4: Zarf köşegen dikiş çizgileri yazının altından geçerek çerçeve iç sınırına kadar uzanır
    ic_kose_x = R - p['cerceve_gen']
    ic_kose_y = H - p['cerceve_gen']
    dikis_zarf = []
    dikis_zarf += _kesik_cizgi((-ic_kose_x, ic_kose_y), (-16, p['zarf_y_uc'] - 6))
    dikis_zarf += _kesik_cizgi((ic_kose_x, ic_kose_y), (16, p['zarf_y_uc'] - 6))
    dikis_zarf_eng = [d.buffer(kg * 0.75).difference(v_kapak.buffer(0.8)) for d in dikis_zarf]

    pul_x, pul_y, pw, ph = 64.0, 137.0, 15.0, 18.0
    pul_dis = _tirtikli_pul(pul_x, pul_y, pw, ph, dis_r=0.85)
    pul_ic = box(pul_x - pw / 2 + 2.4, pul_y - ph / 2 + 2.4, pul_x + pw / 2 - 2.4, pul_y + ph / 2 - 2.4)
    dalgalar = []
    for dy in (-4.5, -1.5, 1.5, 4.5):
        pts = [(pul_x - 20.0 + i * 2.0, pul_y + dy + 1.0 * math.sin(i * 0.9)) for i in range(11)]
        dalgalar.append(LineString(pts).buffer(0.28).difference(v_kapak.buffer(1.0)).difference(yazi_geom.buffer(1.2)))

    l1_eng = [y_.exterior.buffer(0.32) for y_ in yildizlar]
    l1_eng += [d for d in dikis_zarf_eng if not d.is_empty]
    l1_eng += [pul_dis.exterior.buffer(0.32), pul_ic.exterior.buffer(0.28)] + [d for d in dalgalar if not d.is_empty]

    # (L3_ayiciklar, L4_ayaklar ve L4_burunlar yukarıda L2 destek hesabı için kuruldu)

    # ---- L4_mektup (katman 4) & L5_kalp_muhur (katman 5) ----
    mw, mh = 42.0, 28.0
    mcx, mcy = 0.0, 88.0
    mektup_lokal = rrect(mcx - mw / 2, mcy - mh / 2, mcx + mw / 2, mcy + mh / 2, 2.0)
    mektup_sade = affinity.rotate(mektup_lokal, -3.5, origin=(mcx, mcy))

    # Yorum 2: 3 parmaklı patiler ve parmak ayırıcı çizgiler -3.5° eğimle döndürülür
    def _pati_3parmak(px, py, yon_x):
        parmaklar = [Point(px, py + dy).buffer(1.8, quad_segs=14) for dy in (-2.4, 0.0, 2.4)]
        avuc = affinity.scale(Point(px + yon_x * 1.5, py).buffer(1, quad_segs=16), 3.4, 3.8)
        g_ = unary_union(parmaklar + [avuc]).buffer(0.2)
        ciz1 = LineString([(px - 1.4, py - 1.2), (px + 1.4, py - 1.2)]).buffer(0.22)
        ciz2 = LineString([(px - 1.4, py + 1.2), (px + 1.4, py + 1.2)]).buffer(0.22)
        g_rot = affinity.rotate(g_, -3.5, origin=(px, py))
        e_rot = [
            g_rot.exterior.buffer(0.30),
            affinity.rotate(ciz1, -3.5, origin=(px, py)),
            affinity.rotate(ciz2, -3.5, origin=(px, py)),
        ]
        return g_rot, e_rot

    pati_sol, pati_sol_eng = _pati_3parmak(mcx - mw / 2 + 0.5, mcy + 1.2, -1)
    pati_sag, pati_sag_eng = _pati_3parmak(mcx + mw / 2 - 0.5, mcy - 0.2, 1)
    mektup_geom = unary_union([mektup_sade, pati_sol, pati_sag]).buffer(0)

    kalp_muhur = _kalp(mcx, mcy + 0.5, olcek=1.45, aci=-3.5)

    mektup_ciz_lokal = unary_union([
        LineString([(mcx - mw / 2 + 1.5, mcy - mh / 2 + 1.5), (mcx, mcy + 2.5), (mcx + mw / 2 - 1.5, mcy - mh / 2 + 1.5)]).buffer(0.32),
        LineString([(mcx - mw / 2 + 1.5, mcy + mh / 2 - 1.5), (mcx, mcy)]).buffer(0.28),
        LineString([(mcx + mw / 2 - 1.5, mcy + mh / 2 - 1.5), (mcx, mcy)]).buffer(0.28),
    ])
    mektup_cizgiler = (
        affinity.rotate(mektup_ciz_lokal, -3.5, origin=(mcx, mcy))
        .intersection(mektup_sade.buffer(-0.8))
        .difference(kalp_muhur.buffer(0.45))
        .difference(pati_sol.buffer(0.4))
        .difference(pati_sag.buffer(0.4))
    )
    mektup_cizgiler = unary_union([mektup_cizgiler] + pati_sol_eng + pati_sag_eng)

    ayicik_eng = [
        e.difference(mektup_geom.buffer(0.4)).difference(ayaklar_geom.buffer(0.3)).difference(burunlar_geom.buffer(0.3))
        for e in (eng_l + eng_r)
    ]

    # ---- Kaide (K2_taban_ust katman 0, K1_taban_alt katman -1) ----
    k2_oval = affinity.scale(Point(0, 0).buffer(1, quad_segs=64), p['kaide_gen'] / 2, p['kaide_der'] / 2)
    k1_oval = affinity.scale(Point(0, 0).buffer(1, quad_segs=64), p['kaide_gen'] / 2 + p['kaide_alt_ek'], p['kaide_der'] / 2 + p['kaide_alt_ek'] * 0.6)

    yb = p['yuva_bosluk']
    yuva_l = box(-p['dil_x'] - p['dil_gen'] / 2 - yb, -yb, -p['dil_x'] + p['dil_gen'] / 2 + yb, t + yb)
    yuva_r = box(p['dil_x'] - p['dil_gen'] / 2 - yb, -yb, p['dil_x'] + p['dil_gen'] / 2 + yb, t + yb)
    yuvalar = [yuva_l, yuva_r]

    k2_geom = k2_oval.difference(unary_union(yuvalar))
    k1_geom = k1_oval.difference(unary_union(yuvalar))

    # ---- Sözlük kurulumu ----
    parts['K1_taban_alt'] = dict(
        katman=-1, duzlem='yatay', y_ust=H + t, geom=k1_geom,
        not_='büyük oval alt kaide (diller tam geçer)',
    )
    parts['K2_taban_ust'] = dict(
        katman=0, duzlem='yatay', y_ust=H, geom=k2_geom,
        not_='üst oval kaide (tek yuva)',
    )
    parts['L1_arka_plaka'] = dict(
        katman=1, geom=l1_geom, engrave=l1_eng,
        gecme={'yuvalar': ['K2_taban_ust', 'K1_taban_alt'], 'taban': None, 'omuz': 'K2_taban_ust'},
        not_='kemer arka plaka + çift geçme dili + yıldız/zarf/tırtıklı posta pulu ENGRAVE',
    )
    parts['L2_cerceve_ve_bulut'] = dict(
        katman=2, ust='L1_arka_plaka', geom=l2_geom, engrave=l2_eng,
        not_='kemer çerçeve + V-zarf kapağı + ayrım çizgili bulutlar & 4 yan kalp',
    )
    parts['L2_yazi'] = dict(
        katman=2, ust='L1_arka_plaka', adet=n_harf, geom=yazi_geom,
        not_='SENDING LOVE kabartma harfleri (DejaVuSans-Bold, geniş D/O delikleri, GUIDE ile)',
    )
    parts['L3_ayiciklar'] = dict(
        katman=3, ust='L2_cerceve_ve_bulut', geom=ayiciklar_geom, engrave=ayicik_eng,
        not_='sol fiyonklu & sağ papyonlu ayıcık çifti (%100 L2 destekli)',
    )
    parts['L4_burunlar'] = dict(
        katman=4, ust='L3_ayiciklar', adet=2, geom=burunlar_geom, engrave=burunlar_eng,
        not_='ayıcıkların ayrı katman burun elipsleri + burun/ağız ENGRAVE',
    )
    parts['L4_ayaklar'] = dict(
        katman=4, ust='L3_ayiciklar', adet=2, geom=ayaklar_geom, engrave=ayaklar_eng,
        not_='ayıcıkların ayrı katman ön ayak patileri (döndürülmüş parmak gravürlü)',
    )
    parts['L4_mektup'] = dict(
        katman=4, ust='L3_ayiciklar', geom=mektup_geom, engrave=[mektup_cizgiler],
        tasma_izinli='mektup iki ayıcığın elleri arasındaki boşluğu kapatır',
        not_='3 parmaklı patilerle kavranan kalp mühürlü mektup zarfı',
    )
    parts['L5_kalp_muhur'] = dict(
        katman=5, ust='L4_mektup', geom=kalp_muhur,
        not_='mektup üzerindeki kabartma kalp mühür',
    )

    yigin.kilavuz_ekle(parts, iceri=0.3)
    return parts


BOYA = {
    'K1_taban_alt': '#8c5a3c',
    'K2_taban_ust': '#b07856',
    'L1_arka_plaka': '#dce8ee',
    'L2_cerceve_ve_bulut': '#f7efe6',
    'L2_yazi': '#d63a4e',
    'L3_ayiciklar': '#c89368',
    'L4_burunlar': '#f3dcc4',
    'L4_ayaklar': '#f3dcc4',
    'L4_mektup': '#fffaf4',
    'L5_kalp_muhur': '#d63a4e',
}

if __name__ == '__main__':
    from lazerkit.denetim import denetle, tablo_md, yatay_denetle, yatay_tablo_md
    parts = kur()
    s, c, h = denetle(parts)
    print(tablo_md(s, c, h))
    ys, yh = yatay_denetle(parts, P['t'])
    print(yatay_tablo_md(ys, yh))
