# Üretim raporu — Aşk Postası (Sending Love) — DIY Masaüstü Dekoru

- Malzeme: 3 mm huş kontrplak 3.0 mm · Katman: 5 (toplam 15 mm)
- Montaj dış ölçüsü (G × Y × D): 213.0 × 196.0 × 66.8 mm
- Kesim dosyası: 10 parça · 22 katı
- Levha yerleşimi: `levha-yerlesim` skill'i (`python3 -m lazerkit.yerlesim dxf/ levha/`), bu klasördeki parça DXF'lerinden.
- Kerf telafisi uygulanmadı (CAM/LightBurn'de yapılmalı). Birim mm, 1:1.
- Çıktı geometrisi 0.01 mm toleransla sadeleştirildi (en büyük sapma 0.0100 mm); DXF, SVG, STEP aynı.
- Malzeme: 3.0 mm huş kontrplak (kerf telafisi LightBurn CAM aşamasında verilir).
- LightBurn katmanları: 00 = kesim (siyah), 02 = dolu kazıma ENGRAVE (kırmızı), C01 = yapıştırma kılavuzu GUIDE (mavi).

## Denetimler (sadeleştirme öncesi model)

| Parça | Katman | Üstünde | G × Y (mm) | Katı (izinli) | İnce köprüden kopan | <1 mm ince (mm²) | Dar iç kesim | Destek (mm², oran) | Taşma (mm²) | Çerçeve dışı (mm²) | Kontur sapması (mm) | Kesişme (mm²) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| K1_taban_alt | -1 | — | 213.0 × 66.8 | 1 (1) | 0 | 0.0 | 0 | — | — | — | — | — |
| K2_taban_ust | 0 | — | 205.0 × 62.0 | 1 (1) | 0 | 0.0 | 0 | — | — | — | — | — |
| L1_arka_plaka | 1 | — | 175.0 × 196.0 | 1 (1) | 0 | 0.22 | 0 | — | — | — | — | — |
| L2_cerceve_ve_bulut | 2 | L1_arka_plaka | 175.0 × 190.0 | 1 (1) | 0 | 1.07 | 0 | 15456.8 (100%) | 0.0 | — | — | — |
| L2_yazi | 2 | L1_arka_plaka | 150.0 × 16.98 | 11 (11) | 0 | 2.42 | 0 | 1464.3 (100%) | 0.0 | — | — | — |
| L3_ayiciklar | 3 | L2_cerceve_ve_bulut | 97.82 × 75.31 | 1 (1) | 0 | 0.01 | 0 | 5636.6 (100%) | 0.0 | — | — | — |
| L4_ayaklar | 4 | L3_ayiciklar | 90.69 × 19.84 | 2 (2) | 0 | 0.0 | 0 | 512.3 (100%) | 0.0 | — | — | — |
| L4_burunlar | 4 | L3_ayiciklar | 69.55 × 13.65 | 2 (2) | 0 | 0.0 | 0 | 401.3 (100%) | 0.0 | — | — | — |
| L4_mektup | 4 | L3_ayiciklar | 51.19 × 30.28 | 1 (1) | 0 | 0.0 | 0 | 1041.0 (84%) | 193.331 (izinli) | — | — | — |
| L5_kalp_muhur | 5 | L4_mektup | 15.4 × 13.14 | 1 (1) | 0 | 0.25 | 0 | 125.2 (100%) | 0.0 | — | — | — |

Aynı katmanda çakışma (3B girişim): yok ✔

**Denetim sonucu: bütün denetimler geçti ✔**

**Kaide, geçme ve 3B girişim:**

- geçme L1_arka_plaka → K2_taban_ust: boşluk (sol, sağ, arka, ön) [0.12, 0.12, 0.12, 0.12] mm (izin 0.05–0.3) ✔
- geçme L1_arka_plaka → K2_taban_ust: boşluk (sol, sağ, arka, ön) [0.12, 0.12, 0.12, 0.12] mm (izin 0.05–0.3) ✔
- geçme L1_arka_plaka → K1_taban_alt: boşluk (sol, sağ, arka, ön) [0.12, 0.12, 0.12, 0.12] mm (izin 0.05–0.3) ✔
- geçme L1_arka_plaka → K1_taban_alt: boşluk (sol, sağ, arka, ön) [0.12, 0.12, 0.12, 0.12] mm (izin 0.05–0.3) ✔
- oturma L1_arka_plaka → dil ucu = alt levha alt yüzü: açıklık 0.0 mm ✔
- oturma L1_arka_plaka → K2_taban_ust (omuz): açıklık 0.0 mm ✔
- devrilme: ağırlık merkezi yerden 72.2 mm, kaide payı (sol, sağ, arka, ön) [106.23, 106.19, 35.87, 30.93] mm, en küçük devrilme açısı 23.2° (hata < 5.0°, uyarı pay/yükseklik < 0.15) ✔

Girişim ve geçme: geçti ✔


## STEP yeniden okuma

| Parça | Katı | Hacim (mm³) | Beklenen (mm³) | Fark (%) |
|---|---|---|---|---|
| K1_taban_alt | 1 | 33011.4 | 33011.4 | 0.0 |
| K2_taban_ust | 1 | 29431.9 | 29431.9 | 0.0 |
| L1_arka_plaka | 1 | 90731.0 | 90731.0 | 0.0 |
| L2_cerceve_ve_bulut | 1 | 46370.1 | 46370.1 | 0.0 |
| L2_yazi | 11 | 4391.5 | 4391.5 | 0.0 |
| L3_ayiciklar | 1 | 16909.4 | 16909.4 | 0.0 |
| L4_ayaklar | 2 | 1537.0 | 1537.0 | 0.0 |
| L4_burunlar | 2 | 1204.0 | 1204.0 | 0.0 |
| L4_mektup | 1 | 3702.9 | 3702.9 | 0.0 |
| L5_kalp_muhur | 1 | 375.5 | 375.5 | 0.0 |

Montaj: 22 katı okundu (beklenen 22).

## STEP konum ve 3B girişim (üretilen montaj.step, modelle karşılaştırma)

- Konum: her katı modeldeki yerinde ✔ (sapma ≤ 0.02 mm)
- Girişim (katılar arası hacim): yok ✔

## DXF yeniden okuma

| Parça | CUT_OUTER | CUT_INNER | ENGRAVE | SCORE | GUIDE | Açık kesim konturu |
|---|---|---|---|---|---|---|
| K1_taban_alt | 1 | 2 | 0 | 0 | 0 | 0 |
| K2_taban_ust | 1 | 2 | 0 | 0 | 0 | 0 |
| L1_arka_plaka | 1 | 0 | 48 | 0 | 12 | 0 |
| L2_cerceve_ve_bulut | 1 | 3 | 45 | 0 | 1 | 0 |
| L2_yazi | 11 | 2 | 0 | 0 | 0 | 0 |
| L3_ayiciklar | 1 | 0 | 53 | 0 | 7 | 0 |
| L4_ayaklar | 2 | 0 | 20 | 0 | 0 | 0 |
| L4_burunlar | 2 | 0 | 8 | 0 | 0 | 0 |
| L4_mektup | 1 | 0 | 8 | 0 | 1 | 0 |
| L5_kalp_muhur | 1 | 0 | 0 | 0 | 0 | 0 |

Determinizm: DXF'ler bayt düzeyinde aynı ✔; farklı Python süreçlerinde (PYTHONHASHSEED 0–5) aynı ✔.

## Sonuç

Bütün denetimler geçti ✔

## Montaj sırası

1. 1. L1_arka_plaka üzerine C01 GUIDE çizgilerini hizalayarak L2_cerceve_ve_bulut ve L2_yazi ("SENDING LOVE") harflerini yapıştırın.
2. 2. L2_cerceve_ve_bulut üzerine L3_ayiciklar parçasını yapıştırın.
3. 3. L3_ayiciklar üzerine L4_burunlar, L4_ayaklar ve L4_mektup parçalarını GUIDE rehberlerine göre yapıştırın.
4. 4. L4_mektup üzerine L5_kalp_muhur parçasını yapıştırın.
5. 5. Pano altındaki iki geçme diline önce K2_taban_ust, ardından K1_taban_alt kaide plakasını alttan geçirin (diller iki kattan tam geçer).
6. 6. DIY boyama: Boyama işlemlerini parçaları yapıştırmadan önce akrilik boya ile yapmanız önerilir.

## NX / LightBurn

- `montaj.step`: NX > Dosya > İçe Aktar > STEP; her parça ayrı bileşen, adlar korunur.
- `step/`: parçalar XY düzleminde düz, kalınlık +Z.
- `dxf/`: mm, 1:1; CUT_OUTER ve CUT_INNER siyah (LightBurn 00), ENGRAVE ve SCORE kırmızı (LightBurn 02), GUIDE (yapıştırma kılavuzu) mavi (LightBurn C01).
- `svg/`: LightBurn içe aktarma; renkler katmanlara eşlenir: 00 siyah = kesim (önce iç şekiller), 02 kırmızı = kazıma (dolu + çizgi).
