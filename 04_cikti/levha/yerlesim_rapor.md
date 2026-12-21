# Levha yerleşimi — Aşk Postası (Sending Love)

- Girdi: `/home/antigravity/serkanerzan-bit/21122026/04_cikti/dxf` (10 parça DXF)
- Levha 400 × 400 mm, kenar payı 5 mm (kullanılabilir 390 × 390), parçalar arası en az 3 mm, açı serbest (5° adım + en küçük çevreleyen dikdörtgen yönü)
- Büyük ve dolgun iç boşluklara parça konabilir; kesimde **önce iç şekiller** (LightBurn: Optimizasyon → "Cut inner shapes first").
- Renkler LightBurn paleti: 00 siyah = kesim, 02 kırmızı = kazıma, T1 = parça adı (LABEL) ve levha sınırı (LEVHA); T1 araç katmanı kesilmez.
- Kerf telafisi CAM'de (LightBurn) yapılır.

| Levha | Parça | Doluluk (%) |
|---|---|---|
| 1 | 10 | 47.4 |

Doluluk = parça malzeme alanı / levha alanı (desen boşlukları malzeme sayılmaz).

## Denetim

- Her parça tam bir kez: ✔
- Levha içinde: ✔
- En az aralık 3.0 mm (istenen ≥ 3): ✔
- levha_1.dxf yeniden okuma: dış kontur 22 (beklenen 22), açık kesim konturu 0 ✔
- Deterministik (aynı girdi → aynı DXF baytları): ✔

## Sonuç

Bütün denetimler geçti ✔

Parça konumları: `yerlesim.csv` (parça DXF koordinatı kökene göre açı ile döndürülüp x, y ötelenir).
