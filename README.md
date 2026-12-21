# 21122026 — Aşk Postası (Sending Love) DIY Lazer Kesim Masaüstü Dekoru

Sevgililer Günü temalı, boyanabilir ham 3 mm huş kontrplaktan üretilen **5 katmanlı + çift katlı oval kaideli** masaüstü DIY kiti (`175 × 190 mm` pano, `213 × 66.8 mm` kaide).

## Klasör Yapısı
- `00_referans/` — `konsept-asistani` çıktıları (`girdi/`, `denemeler/`, `onayli_konsept.png`, `referans_on_gorunum.png`, `brief.md`)
- `01_okuma/` — Okuma raporu (`okuma.md`, `okuma.json`) ve referans kırpımları
- `02_cizim/` — Parametrik CAD (`model.py`), 2B/3B görselleştirme (`ciz.py`), üretim (`uret.py`) ve Kontrol geri bildirimleri (`geri_bildirim.json`)
- `03_onay/` — Çevrimdışı 3B inceleme (`goruntuleyici.html`, `model.json`), sayısal denetim (`denetim.md`) ve ONAY 2 (`onay2.md`)
- `04_cikti/` — Üretim dosyaları (`dxf/`, `svg/`, `step/`, `montaj.step`, `bom.csv`, `rapor.md`)

## Yeniden Üretim Komutları
```bash
python3 02_cizim/model.py
NODE_PATH=$(npm root -g) python3 02_cizim/ciz.py
python3 02_cizim/uret.py
```
