"""02_cizim/uret.py — DXF, LightBurn SVG, STEP, montaj.step, BOM ve üretim raporu."""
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
from lazerkit.uret import uret  # noqa: E402

if __name__ == '__main__':
    cikti_dir = os.path.join(KOK, '04_cikti')
    montaj_sirasi = [
        '1. L1_arka_plaka üzerine C01 GUIDE çizgilerini hizalayarak L2_cerceve_ve_bulut ve L2_yazi ("SENDING LOVE") harflerini yapıştırın.',
        '2. L2_cerceve_ve_bulut üzerine L3_ayiciklar parçasını yapıştırın.',
        '3. L3_ayiciklar üzerine L4_burunlar, L4_ayaklar ve L4_mektup parçalarını GUIDE rehberlerine göre yapıştırın.',
        '4. L4_mektup üzerine L5_kalp_muhur parçasını yapıştırın.',
        '5. Pano altındaki iki geçme diline önce K2_taban_ust, ardından K1_taban_alt kaide plakasını alttan geçirin (diller iki kattan tam geçer).',
        '6. DIY boyama: Boyama işlemlerini parçaları yapıştırmadan önce akrilik boya ile yapmanız önerilir.',
    ]
    ek_notlar = [
        'Malzeme: 3.0 mm huş kontrplak (kerf telafisi LightBurn CAM aşamasında verilir).',
        'LightBurn katmanları: 00 = kesim (siyah), 02 = dolu kazıma ENGRAVE (kırmızı), C01 = yapıştırma kılavuzu GUIDE (mavi).',
    ]
    uret(
        model.kur,
        model.P['t'],
        cikti_dir,
        'Aşk Postası (Sending Love) — DIY Masaüstü Dekoru',
        malzeme='3 mm huş kontrplak',
        montaj_sirasi=montaj_sirasi,
        ek_notlar=ek_notlar,
    )
    print('Üretim tamamlandı ->', cikti_dir)
