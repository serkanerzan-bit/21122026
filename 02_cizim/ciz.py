"""02_cizim/ciz.py — 2B karşılaştırma görselleri + 3B görüntüleyici çıktısı."""
import os
import sys

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LAZERKIT_DIR = os.environ.get(
    'LAZERKIT',
    '/home/antigravity/.gemini/skills/tasarim-asistani/scripts',
)
sys.path.insert(0, LAZERKIT_DIR)
sys.path.insert(0, os.path.join(KOK, '02_cizim'))

import model  # noqa: E402
from lazerkit.ciz import tum_gorseller  # noqa: E402
from lazerkit.denetim import denetle, tablo_md, yatay_denetle, yatay_tablo_md  # noqa: E402
from lazerkit.goruntuleyici import yaz as goruntuleyici_yaz  # noqa: E402

if __name__ == '__main__':
    parts = model.kur()
    s, c, h = denetle(parts)
    ys, yh = yatay_denetle(parts, model.P['t'])
    assert h == 0 and yh == 0, f'Sayısal denetim hatası: h={h}, yh={yh}'

    cizim_dir = os.path.join(KOK, '02_cizim')
    onay_dir = os.path.join(KOK, '03_onay')
    os.makedirs(onay_dir, exist_ok=True)

    ref_tam = os.path.join(KOK, '00_referans', 'referans_on_gorunum.png')
    ref_kirpim = os.path.join(KOK, '01_okuma', 'kirpim_ayiciklar.png')

    yakin = [
        ('ayiciklar', (-65, 22, 65, 118), (620, 170, 1380, 680)),
        ('zarf_yazi', (-85, 108, 85, 188), (540, 560, 1460, 1000)),
        ('kaide', (-110, 178, 110, 200), (450, 900, 1550, 1080)),
    ]
    tum_gorseller(parts, cizim_dir, ref_kirpim, 'tur6', boya=model.BOYA, yakin_planlar=yakin, referans_tam=ref_tam)

    tamamlanan = [
        {'zaman': '2026-12-21T19:36:00.105Z', 'cevap': 'Burun elipsi 9.4x6.8 mm büyütüldü; ağız/burun içine, gözler yukarı-dışa yeniden yerleştirildi.'},
        {'zaman': '2026-12-21T19:36:24.405Z', 'cevap': 'Mektubu tutan patilerin parmak çizgileri -3.5° döndürüldü; ayak parmakları ayak açısıyla hizalandı.'},
        {'zaman': '2026-12-21T19:36:51.825Z', 'cevap': 'Ön ayaklar L4_ayaklar ayrı katmanına taşındı.'},
        {'zaman': '2026-12-21T19:37:17.575Z', 'cevap': 'L1 zarf dikiş çizgileri çerçeve iç sınırına uzatıldı.'},
        {'zaman': '2026-12-21T19:37:49.811Z', 'cevap': 'Yan kalplerin çerçeve sınırına 0.8 mm ENGRAVE ayrım çizgisi eklendi.'},
        {'zaman': '2026-12-21T19:42:40.123Z', 'cevap': 'Bulut iç kazıma çizgisi kaldırıldı ve alt bulut sınırı V-kapaktan yukarı taşındı.'},
        {'zaman': '2026-12-21T19:43:30.709Z', 'cevap': 'Tüm bulutların çerçeve/V-kapak sınırına 0.8 mm ENGRAVE ayrım çizgisi eklendi.'},
        {'zaman': '2026-12-21T19:44:04.770Z', 'cevap': 'Burun elipsleri L4_burunlar ayrı katmanına taşındı.'},
        {'zaman': '2026-12-21T19:50:24.070Z', 'cevap': 'Bulut ve kalp ayrım çizgileri çerçevenin iç konturu boyunca kesilecek şekilde düzeltildi.'},
        {'zaman': '2026-12-21T19:51:19.834Z', 'cevap': 'Katman 2 (L2_cerceve_ve_bulut) ayıcıkların baş ve omuz arkasını %100 destekleyecek şekilde dolduruldu.'},
    ]
    goruntuleyici_yaz(
        parts,
        model.P['t'],
        onay_dir,
        'Aşk Postası (Sending Love) — DIY Masaüstü Dekoru',
        tur=6,
        boya=model.BOYA,
        tamamlanan_turlar=[1, 2, 3, 4, 5],
        tamamlanan_isaretler=tamamlanan,
    )

    with open(os.path.join(onay_dir, 'denetim.md'), 'w', encoding='utf-8') as f:
        f.write('# Sayısal Denetim Raporu\n\n')
        f.write(tablo_md(s, c, h) + '\n\n')
        f.write(yatay_tablo_md(ys, yh) + '\n')

    print('2B görseller ve 3B görüntüleyici üretildi.')
