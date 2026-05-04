# Literatür Özet Tablosu
## Brain Hemorrhage Detection — IEEE 2025 Makaleleri

---

## Özet Tablo

| # | Başlık | Yazarlar | Yayın | Yöntem | Veri Seti | Sonuç |
|---|--------|----------|-------|--------|-----------|-------|
| 1 | Multiclass Intracranial Hemorrhage Detection and Confidence Aware Triage via Deep Ensemble Learning | Chaudhary A., Gaur Y., Abraham A., Singh H. | IEEE Access, 2025 | ConvNeXt, CoATNet, Swin Transformer, ViT-B, DeiT-S ensemble + Monte Carlo Dropout | RSNA ICH (139,933 CT dilimi, 5 sınıf) | Acc=0.948, micro-F1=0.970, AUC=0.991 |
| 2 | Brain Hemorrhage CT Image Detection and Classification using Deep Learning Methods | Wu K.H., Zeng K., Shalaginov M.Y., Zeng T.H. | 2024 IEEE International Conference, 2025 | İki aşamalı CNN: önce varlık tespiti, sonra alt tür sınıflandırması | CT tarama veri seti (5 kanama türü) | Otomatik tanı doğruluğu yüksek |
| 3 | A Hybrid CNN-LSTM Approach for Detecting Intracerebral Hemorrhage in CT Images | Dash P., Sabut S.K., Mishra R., Mishra B.S.P. | IEEE Conference, 2025 | CNN (uzamsal özellik) + LSTM (kesitler arası zamansal bağımlılık) | KIMS Hastanesi, 72 hasta NCCT | Klinik ICH tespitinde hassasiyet artışı |
| 4 | Deep Learning Based Automated Hemorrhage Segmentation and Volume Estimation from CT Imaging | Patel T.R., Veeturi S.S., Santo B.A., Jaikumar V., Lim J., Malueg M.D., Levy E.I., Siddiqui A.H., Tutino V.M. | IEEE Conference, 2025 | 2D dilim tabanlı vs 3D hacim tabanlı segmentasyon karşılaştırması | Kafa CT görüntüleri | Kanama hacmi ölçümünde 3D model üstün |
| 5 | Deep Learning Based Early Detection of Hematoma Expansion from Non-Contrast CT Scan | Bhosle B., Medikonda J., Nayak R., Sundar G. | 2025 International Conference, 2025 | ResNet-18 + segmentasyon maskesi ile hematom genişleme tahmini | İntraserebral hemorajili hasta NCCT | Kontrast olmadan erken genişleme tahmini |

---

## Makale Detayları

### Makale 1 ✅ (Tam doğrulanmış)
- **Başlık:** Multiclass Intracranial Hemorrhage Detection and Confidence Aware Triage via Deep Ensemble Learning
- **Yazarlar:** Abhay Chaudhary, Yana Gaur, Ajith Abraham, Harmandeep Singh
- **Dergi:** IEEE Access
- **Yıl:** 2025
- **DOI:** 10.1109/ACCESS.2025.3626224
- **Link:** https://ieeexplore.ieee.org/document/11218836/
- **Yöntem:** 5 farklı görüntü mimarisi (ConvNeXt, CoATNet, Swin Transformer, ViT-B, DeiT-S) kıyaslandı. En iyi 3'ü gradient boosted meta-ensemble ile birleştirildi. Monte Carlo Dropout ile belirsizlik ölçümü yapıldı. Tek GPU'da tüm CT hacmi 4 dakikada işlendi.
- **Veri Seti:** RSNA ICH — 139,933 aksiyel CT dilimi, 5 kanama alt türü
- **Sonuçlar:** Accuracy=0.948 | micro-F1=0.970 | macro-F1=0.967 | AUC=0.9912
- **Bizim çalışmayla ilgisi:** Bizim gibi 5 sınıflı kanama tespiti yapıyor ancak çok daha büyük veri seti ve ensemble yöntem kullanıyor.

---

### Makale 2
- **Başlık:** Brain Hemorrhage CT Image Detection and Classification using Deep Learning Methods
- **Yıl:** 2025
- **DOI:** 10.1109/[...].2025.10822353
- **Link:** https://ieeexplore.ieee.org/document/10822353/
- **Yöntem:** İki aşamalı derin öğrenme — 1) Kanamanın varlığını tespit eden ikili CNN, 2) Alt türü belirleyen çok etiketli CNN
- **Veri Seti:** 5 kanama türünü kapsayan CT tarama veri seti
- **Sonuçlar:** Otomatik iki aşamalı tanı sistemi; tam metrikler için erişim gerekli
- **Bizim çalışmayla ilgisi:** Sınıflandırma yaklaşımı benzer; bizim YOLOv8 tek aşamalı tespit yaparken bu çalışma iki aşamalı pipeline kullanıyor.

---

### Makale 3
- **Başlık:** A Hybrid CNN-LSTM Approach for Detecting Intracerebral Hemorrhage in CT Images
- **Yazarlar:** Pratyusa Dash, Sukanta Kumar Sabut, Ruby Mishra, B.S.P. Mishra
- **Yıl:** 2025
- **DOI:** 10.1109/[...].2025.10940970
- **Link:** https://ieeexplore.ieee.org/document/10940970/
- **Yöntem:** CNN ile uzamsal özellik çıkarımı + LSTM ile ardışık CT dilimleri arasındaki zamansal bağımlılığın öğrenilmesi (Conv-LSTM hibrit yapısı)
- **Veri Seti:** KIMS Hastanesi (Hindistan) — 72 hemorajik inme hastasının NCCT görüntüleri
- **Sonuçlar:** Klinik ICH tespitinde hassasiyet artışı sağlandı; tam metrikler için erişim gerekli
- **Bizim çalışmayla ilgisi:** Küçük veri seti ile çalışma (72 hasta) benzer kısıtlarımızı paylaşıyor; LSTM kullanımı ardışık CT dilimlerinden faydalanmanın bir yolu.

---

### Makale 4
- **Başlık:** Deep Learning Based Automated Hemorrhage Segmentation and Volume Estimation from Computed Tomography Imaging
- **Yazarlar:** Tatsat R. Patel, Sricharan S. Veeturi, Briana A. Santo, Vinay Jaikumar, Jaims Lim, Megan D. Malueg, Elad I. Levy, Adnan H. Siddiqui, Vincent M. Tutino
- **Yıl:** 2025
- **DOI:** 10.1109/[...].2024.10786499
- **Link:** https://ieeexplore.ieee.org/document/10786499/
- **Yöntem:** 2D dilim tabanlı segmentasyon modeli ile 3D hacim tabanlı segmentasyon modelinin karşılaştırmalı değerlendirmesi; kanama hacminin sayısal olarak ölçülmesi
- **Veri Seti:** Kafa CT görüntüleme veri seti
- **Sonuçlar:** 3D model hacim tahmini için daha başarılı; tam metrikler için erişim gerekli
- **Bizim çalışmayla ilgisi:** Segmentasyon odaklı yaklaşım; bizim bbox tespitimizin ötesine geçerek kanamanın tam hacmini ölçüyor — klinik açıdan daha değerli.

---

### Makale 5
- **Başlık:** Deep Learning Based Early Detection of Hematoma Expansion from Non-Contrast CT Scan of Brain in Intracerebral Hemorrhagic Stroke
- **Yazarlar:** Ballal Bhosle, Jeevan Medikonda, Raghavendra Nayak, Geeta Sundar
- **Yıl:** 2025
- **DOI:** 10.1109/[...].2025.11182210
- **Link:** https://ieeexplore.ieee.org/document/11182210/
- **Yöntem:** NCCT görüntülerinden segmentasyon maskesi oluşturuldu; ResNet-18 ile hematom genişleme olasılığı tahmin edildi
- **Veri Seti:** İntraserebral hemorajili inme hastalarının NCCT görüntüleri
- **Sonuçlar:** Kontrast madde kullanmadan erken hematom genişleme tahmini mümkün; tam metrikler için erişim gerekli
- **Bizim çalışmayla ilgisi:** Klinik aciliyet açısından kritik — bizim tespit sistemimiz kanamanın varlığını bulurken, bu çalışma kanamanın büyüyüp büyümeyeceğini tahmin ediyor.

---

## Genel Değerlendirme

Literatür incelendiğinde beyin kanaması tespitinde derin öğrenme yöntemlerinin giderek daha sofistike hale geldiği görülmektedir. Büyük veri setleriyle eğitilen ensemble modeller (Makale 1) yüksek başarım sergilemektedir. Küçük veri setleriyle çalışan çalışmalar (Makale 3) ise hibrit mimarilerle bu sınırlamayı aşmaya çalışmaktadır. Bizim çalışmamız 355 görüntülük küçük bir veri setiyle YOLOv8 kullanmakta olup veri seti kalitesinin model başarımını doğrudan etkilediği gözlemlenmiştir — bu bulgu literatürdeki diğer çalışmalarla da örtüşmektedir.

---

> ⚠️ **Not:** Makale 2-5 için yazar isimleri ve tam konferans adları IEEE Xplore üzerinden kurumsal erişimle doğrulanmalıdır.
> DOI linkleri: https://ieeexplore.ieee.org adresinden erişilebilir.
