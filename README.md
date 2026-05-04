# BM 480 Derin Öğrenme — 3. Proje
## Brain Hemorrhage Detection with YOLOv8

---

## Proje Hakkında

Bu proje, BM 480 Derin Öğrenme dersi kapsamında hazırlanmıştır. Roboflow üzerinden temin edilen **355 adet beyin CT görüntüsü** kullanılarak YOLOv8 tabanlı bir nesne tespit sistemi geliştirilmiştir. Amaç; yalnızca modeli çalıştırmak değil, veri–model–metrik ilişkisini anlayarak kontrollü deneyler ve hata analizi yapmaktır.

### Tespit Edilen Sınıflar (Kanama Türleri)

| Sınıf | Açıklama | CT Görünümü |
|-------|----------|-------------|
| **EDH** | Epidural Hematom — kafatası ile dura arası | Mercek şekli, kenarda |
| **SDH** | Subdural Hematom — dura altı | Ay şekli, yüzeye yapışık |
| **SAH** | Subaraknoid Hemoraji — beyin zarları arası | İnce çizgiler, kıvrımlarda |
| **IPH** | İntraparankimal Hemoraji — beyin dokusu içi | Net sınırlı beyaz kütle |
| **IVH** | İntraventriküler Hemoraji — ventriküller içi | Ventrikülde parlak alan |

---

## Klasör Yapısı

```
Object_Detection/
├── brain hemorrhage detection/   ← Veri seti (YOLO formatı)
│   ├── train/images + labels     ← 285 görüntü
│   ├── valid/images + labels     ← 35 görüntü
│   ├── test/images + labels      ← 35 görüntü
│   └── data.yaml                 ← YOLOv8 veri seti konfigürasyonu
│
├── runs/detect/runs/
│   ├── baseline/                 ← Baseline eğitim çıktıları
│   └── ablation_imgsz960/        ← Ablasyon A çıktıları
│
├── label_gallery/
│   ├── gallery.png               ← 20 görüntülük label doğrulama galerisi
│   └── *.jpg                     ← Ayrı ayrı görüntüler
│
├── error_analysis/
│   ├── false_positives/          ← 6 FP örneği
│   └── false_negatives/          ← 6 FN örneği
│
├── split_dataset.py              ← Veri bölme scripti
├── label_validation.py           ← Label doğrulama galerisi scripti
├── train_baseline.py             ← Baseline eğitim scripti
├── train_ablation_a.py           ← Ablasyon A (imgsz=960) scripti
├── ablation_b_nms.py             ← Ablasyon B (NMS IoU) scripti
├── ablation_c_conf.py            ← Ablasyon C (confidence sweep) scripti
├── error_analysis.py             ← FP/FN hata analizi scripti
├── requirements.txt
└── venv/                         ← Python sanal ortamı
```

---

## Kurulum

```bash
cd /Users/barisaslan/Desktop/Object_Detection
python3 -m venv venv
venv/bin/pip install -r requirements.txt
```

---

## Adım Adım Yapılanlar

### 1. Veri Seti Hazırlığı

- **Kaynak:** [Roboflow — Brain Hemorrhage Detection](https://universe.roboflow.com/yolo-v5-h7oh7/brain-hemorrhage-detection-8f8o0)
- **Format:** YOLOv8 (images + labels + data.yaml)
- **Toplam:** 355 görüntü, 5 sınıf

Veri seti Roboflow'dan yalnızca `train` klasörü olarak geldiği için `split_dataset.py` ile bölündü:

```bash
venv/bin/python split_dataset.py
# train: 285 | valid: 35 | test: 35  (80/10/10, seed=42)
```

> **seed=42** sabit tutuldu — ödev şartı gereği aynı bölünme her çalıştırmada tekrar üretilmeli.

---

### 2. Label Doğrulama Galerisi

20 rastgele görüntü seçilerek mevcut bbox etiketleri görselleştirildi.

```bash
venv/bin/python label_validation.py
# Çıktı: label_gallery/gallery.png
```

**Veri seti gözlemleri:**
- Birçok görüntüde etiket **tamamen eksik** (görünür kanama olmasına rağmen)
- Bazı bbox'lar çok küçük ve kafatası kenarına yapışık
- Bazı bbox'ların kanama dokusu yerine kemik-doku sınırını çerçevelediği görüldü
- Bu sorunlar modelin düşük recall değerinin temel nedenidir

---

### 3. Baseline Eğitim

```bash
venv/bin/python train_baseline.py
```

| Parametre | Değer |
|-----------|-------|
| Model | YOLOv8n |
| imgsz | 640 |
| epochs | 50 (erken durdurma: patience=10) |
| batch | 16 |
| seed | 42 |

**Sonuçlar (en iyi epoch: 46):**

| Metrik | Değer |
|--------|-------|
| mAP@0.5 | 0.6152 |
| mAP@0.5:0.95 | 0.2758 |
| Precision | 0.7822 |
| Recall | 0.5513 |

En iyi ağırlık: `runs/detect/runs/baseline/weights/best.pt`

---

### 4. Ablasyon Çalışmaları

> **Ablasyon:** Her seferinde yalnızca tek bir parametre değiştirilerek baseline ile karşılaştırılır. Böylece hangi değişikliğin performansı etkilediği net olarak görülür.

#### A) Görüntü Boyutu: 640 → 960

```bash
venv/bin/python train_ablation_a.py
```

| Metrik | Baseline (640) | Ablasyon A (960) |
|--------|---------------|-----------------|
| mAP@0.5 | 0.6152 | 0.4960 |
| mAP@0.5:0.95 | 0.2758 | 0.2313 |
| Precision | 0.7822 | 0.5931 |
| Recall | 0.5513 | 0.5243 |

**Yorum:** 960 daha kötü sonuç verdi. Küçük veri seti (285 görüntü) ve düşürülen batch size (16→8) bunu açıklıyor. Beyin kanamaları zaten büyük nesneler, 640 bu veri için yeterliydi.

---

#### B) NMS IoU Eşiği: 0.50 vs 0.70

```bash
venv/bin/python ablation_b_nms.py
```

| Metrik | IoU=0.50 | IoU=0.70 |
|--------|---------|---------|
| mAP@0.5 | 0.5687 | 0.5660 |
| Precision | 0.8027 | 0.8056 |
| Recall | 0.4913 | 0.4902 |

**Yorum:** Fark ihmal edilebilir düzeyde. Beyin CT görüntülerinde genellikle tek nesne bulunduğundan üst üste binen kutular nadir, NMS eşiği bu veri setinde kritik değil.

---

#### C) Confidence Sweep

```bash
venv/bin/python ablation_c_conf.py
```

| Conf | Precision | Recall | F1 |
|------|-----------|--------|----|
| 0.001 | 0.8027 | 0.4913 | 0.6095 |
| 0.01 | 0.8027 | 0.4913 | 0.6095 |
| **0.05** | **0.7741** | **0.5099** | **0.6148** ← En iyi |
| 0.1 | 0.5741 | 0.5099 | 0.5401 |
| 0.2 | 0.5692 | 0.5175 | 0.5421 |

**Yorum:** `conf=0.05` en iyi F1'i veriyor. Tahmin yaparken bu eşik kullanılmalı.

---

### 5. Hata Analizi

```bash
venv/bin/python error_analysis.py
# Çıktı: error_analysis/false_positives/ ve error_analysis/false_negatives/
```

**Renk kodu:**
- 🟢 Yeşil: Gerçek etiket (GT)
- 🔴 Kırmızı: False Positive
- 🟣 Mor: False Negative
- 🟠 Turuncu: Modelin diğer tahminleri

**Genel bulgular:**
- FP'lerin çoğu eksik etiketli görüntülerden kaynaklanıyor olabilir
- FN'ler küçük, kenarda ve ince yapılı lezyonlarda yoğunlaşıyor
- Model SAH gibi ince yapılı kanamaları kaçırma eğiliminde

---

## Tüm Ablasyon Özet Tablosu

| Deney | mAP@0.5 | mAP@0.5:0.95 | Precision | Recall | F1 |
|-------|---------|-------------|-----------|--------|----|
| **Baseline (640)** | **0.6152** | **0.2758** | **0.7822** | **0.5513** | **0.6448** |
| Ablasyon A (960) | 0.4960 | 0.2313 | 0.5931 | 0.5243 | 0.5566 |
| Ablasyon B IoU=0.50 | 0.5687 | 0.2833 | 0.8027 | 0.4913 | 0.6095 |
| Ablasyon B IoU=0.70 | 0.5660 | 0.2887 | 0.8056 | 0.4902 | 0.6092 |
| Ablasyon C conf=0.05 | 0.5625 | 0.2810 | 0.7741 | 0.5099 | 0.6148 |

---

## Sıradaki Adımlar

- [ ] Hata analizi tamamlanması (6 FP + 6 FN yorumları)
- [ ] Akış şeması oluşturulması
- [ ] 5 adet IEEE 2025 makalesi literatür özet tablosu
- [ ] IEEE formatında rapor yazımı
- [ ] requirements.txt finalize

---

## Metrik Sözlüğü

| Terim | Açıklama |
|-------|----------|
| **IoU** | İki bbox'ın örtüşme oranı (0–1) |
| **Precision** | Tespit edilenlerin doğruluk oranı |
| **Recall** | Gerçeklerin ne kadarının bulunduğu |
| **F1** | Precision ve Recall'un dengeli ortalaması |
| **mAP@0.5** | IoU≥0.5 eşiğinde ortalama hassasiyet |
| **mAP@0.5:0.95** | IoU 0.5–0.95 arasında ortalama hassasiyet |
| **NMS** | Çakışan kutuları eleyerek en iyisini seçme |
| **Confidence** | Modelin tahmine verdiği güven skoru |
| **Baseline** | Karşılaştırma referansı olan ilk model |
| **Ablasyon** | Tek parametre değiştirerek yapılan kontrollü deney |
| **FP** | False Positive — model gördü, gerçekte yok |
| **FN** | False Negative — gerçekte var, model kaçırdı |
