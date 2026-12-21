# 01 Okuma Raporu — Aşk Postası (*Sending Love*) DIY Masaüstü Standı

## 1. Genel Analiz
- **Ürün Tipi:** `kaideli` (Oval geçme tabanlı, çok katmanlı masaüstü pano)
- **Referans:** [referans_on_gorunum.png](../00_referans/referans_on_gorunum.png) (boyasız 3 mm huş kontrplak, 90° tam karşıdan)
- **Tema & Kullanım:** Sevgililer Günü — kullanıcının kendi boyayacağı **DIY ahşap boyama kiti**. Tüm yüz, kürk, dikiş ve posta pulu detayları boyama rehberi olacak şekilde **lazer gravür (`ENGRAVE`)** ile işlenecektir.

## 2. Katman ve Parça Kurgusu
1. **K1 & K2 — Çift Katlı Oval Kaide:** Altta `K1_taban_alt`, üstte geçme yarıklı `K2_taban_ust`. (Diller her iki kaide katmanından da geçer.)
2. **L1 — Kemer Arka Plaka:** Tam dolu taşıyıcı gövde. Üstte 3 adet gravür 4-köşeli yıldız, zarf alanında harf hizalama rehberi (`C01 GUIDE`) ve sağ altta gravür posta pulu + dalgalı damga.
3. **L2 — Çerçeve, Zarf Kapağı ve Bulutlar:** Kemer dış çerçevesi, alt V-zarf kapağı (kesik dikiş çizgileri `ENGRAVE`), sol/sağ yan bulutlar, üst sağ bulut ve ayıcıkların oturduğu alt bulut.
4. **L3 — Ayıcık Çifti ve Yan Kalpler:** Soldaki ayıcıkta kulak fiyonku ve kirpikler, sağdaki ayıcıkta papyon; yanlarda 2+2 toplam 4 kalp.
5. **L4 — Mektup Zarfı ve `"SENDING LOVE"` Yazısı:** Ayıcıkların tuttuğu zarf + kalın kesim harfler.
6. **L5 — Kalp Mühür:** Mektup zarfının ortasındaki kabartma kalp.

## 3. Kabul Kriterleri (`K1..K7`)
- **K1:** Kemer ve kaide en-boy oranı referansla ±%5 uyumlu (kritik).
- **K2:** Öğe sayıları birebir korunmuş: 2 ayıcık, 1 mektup, 1 kalp mühür, 4 yan kalp, 4 bulut, 3 yıldız, 1 posta pulu/damga (kritik).
- **K3:** Yüz hatları, fiyonk, papyon, pati ve dikiş çizgileri temiz `ENGRAVE` (kritik).
- **K4:** `"SENDING LOVE"` tek satırda okunaklı, kesilebilir kalınlıkta ve V-kapakla çakışmıyor (kritik).
- **K5:** Yüzen/desteksiz parça yok; tüm ayrık öğeler `C01 GUIDE` veya ≥ 2 mm bindirmeyle bağlı (kritik).
- **K6:** Kaideli montaj sağlam; devrilme güvenlik katsayısı ≥ 2.5 (kritik).
- **K7:** Sayısal denetim (`denetim.py`) hata sayısı = 0 (kritik).

## 4. Açık Sorular (ONAY 1 İçin Yanıt Bekleniyor)
1. **Ölçü ve Kalınlık:** Pano için **~175 × 190 mm**, kaide için **~205 × 62 mm** ölçülerini ve **3.0 mm huş kontrplak** malzemeyi onaylıyor musun?
2. **Kaide Yuva Sayısı:** Kaidede **tek yuva** mı (yalnız `L1` arka plaka kaideye geçer), yoksa **çift yuva** mı (`L1` ve `L2` alt kenarları birlikte kaideye geçer) tercih edersin?
3. **Yan Kalpler:** Yanlardaki 4 küçük kalp **ayrı yapıştırılan parça** mı olsun (L1 üzerinde `C01 GUIDE` ile), yoksa DIY montajını kolaylaştırmak için **çerçeveye/bulutlara tek parça olarak mı birleşsin**?
