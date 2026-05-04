import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

fig, ax = plt.subplots(1, 1, figsize=(14, 20))
ax.set_xlim(0, 10)
ax.set_ylim(0, 22)
ax.axis('off')

# Renkler
C_DATA   = '#4A90D9'   # mavi  - veri adımları
C_TRAIN  = '#27AE60'   # yeşil - eğitim adımları
C_ABLAT  = '#E67E22'   # turuncu - ablasyon
C_EVAL   = '#8E44AD'   # mor - değerlendirme
C_REPORT = '#C0392B'   # kırmızı - rapor
C_ARROW  = '#2C3E50'   # koyu - oklar


def draw_box(ax, x, y, w, h, text, color, fontsize=10):
    box = FancyBboxPatch((x - w/2, y - h/2), w, h,
                         boxstyle="round,pad=0.1",
                         facecolor=color, edgecolor='white',
                         linewidth=2, alpha=0.9)
    ax.add_patch(box)
    ax.text(x, y, text, ha='center', va='center',
            fontsize=fontsize, color='white', fontweight='bold',
            wrap=True, multialignment='center')


def draw_arrow(ax, x1, y1, x2, y2):
    ax.annotate('', xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle='->', color=C_ARROW,
                                lw=2.0))


def draw_diamond(ax, x, y, w, h, text, color, fontsize=9):
    diamond = plt.Polygon(
        [[x, y+h/2], [x+w/2, y], [x, y-h/2], [x-w/2, y]],
        closed=True, facecolor=color, edgecolor='white', linewidth=2, alpha=0.9
    )
    ax.add_patch(diamond)
    ax.text(x, y, text, ha='center', va='center',
            fontsize=fontsize, color='white', fontweight='bold',
            multialignment='center')


# ── ADIMLAR ──────────────────────────────────────────

# 1. Veri Seti
draw_box(ax, 5, 21, 6, 0.8,
         '1. Veri Seti İndirme\nRoboflow — Brain Hemorrhage (355 görüntü, 5 sınıf)',
         C_DATA, fontsize=9)
draw_arrow(ax, 5, 20.6, 5, 19.8)

# 2. Veri Bölme
draw_box(ax, 5, 19.4, 6, 0.8,
         '2. Veri Bölme (seed=42)\nTrain %80 (285) | Valid %10 (35) | Test %10 (35)',
         C_DATA, fontsize=9)
draw_arrow(ax, 5, 19.0, 5, 18.2)

# 3. Label Doğrulama
draw_box(ax, 5, 17.8, 6, 0.8,
         '3. Label Doğrulama Galerisi\n20 rastgele görüntü — bbox görselleştirme',
         C_DATA, fontsize=9)
draw_arrow(ax, 5, 17.4, 5, 16.6)

# 4. Veri Seti Yorumu
draw_box(ax, 5, 16.2, 6, 0.8,
         '4. Veri Seti Analizi\nEksik etiket, küçük bbox, düşük kontrast tespiti',
         C_DATA, fontsize=9)
draw_arrow(ax, 5, 15.8, 5, 15.0)

# 5. Baseline Eğitim
draw_box(ax, 5, 14.6, 6, 0.8,
         '5. Baseline Eğitim\nYOLOv8n | imgsz=640 | epochs=50 | patience=10',
         C_TRAIN, fontsize=9)
draw_arrow(ax, 5, 14.2, 5, 13.4)

# 6. Baseline Sonuçları
draw_box(ax, 5, 13.0, 6, 0.8,
         '6. Baseline Sonuçları\nmAP@0.5=0.615 | Precision=0.782 | Recall=0.551',
         C_TRAIN, fontsize=9)
draw_arrow(ax, 5, 12.6, 5, 11.8)

# 7. Ablasyon başlığı
draw_box(ax, 5, 11.4, 6, 0.8,
         '7. Ablasyon Çalışmaları',
         C_ABLAT, fontsize=10)

# Ablasyon A
draw_arrow(ax, 3, 11.0, 2.0, 10.2)
draw_box(ax, 2.0, 9.8, 3.2, 0.8,
         'A) Görüntü Boyutu\nimgsz: 640 → 960\nmAP@0.5=0.496',
         C_ABLAT, fontsize=8)

# Ablasyon B
draw_arrow(ax, 5, 11.0, 5, 10.2)
draw_box(ax, 5, 9.8, 3.2, 0.8,
         'B) NMS IoU Eşiği\n0.50 vs 0.70\nFark ihmal edilebilir',
         C_ABLAT, fontsize=8)

# Ablasyon C
draw_arrow(ax, 7, 11.0, 8.0, 10.2)
draw_box(ax, 8.0, 9.8, 3.2, 0.8,
         'C) Confidence Sweep\n0.001→0.2\nEn iyi: conf=0.05',
         C_ABLAT, fontsize=8)

# Ok birleşimi
draw_arrow(ax, 2.0, 9.4, 2.0, 8.6)
draw_arrow(ax, 5,   9.4, 5,   8.6)
draw_arrow(ax, 8.0, 9.4, 8.0, 8.6)
ax.annotate('', xy=(5, 8.6), xytext=(2.0, 8.6),
            arrowprops=dict(arrowstyle='-', color=C_ARROW, lw=2.0))
ax.annotate('', xy=(8.0, 8.6), xytext=(5, 8.6),
            arrowprops=dict(arrowstyle='-', color=C_ARROW, lw=2.0))
draw_arrow(ax, 5, 8.6, 5, 7.8)

# 8. Ablasyon Karşılaştırma
draw_box(ax, 5, 7.4, 6, 0.8,
         '8. Ablasyon Karşılaştırması\nBaseline en iyi sonucu verdi',
         C_ABLAT, fontsize=9)
draw_arrow(ax, 5, 7.0, 5, 6.2)

# 9. Hata Analizi
draw_box(ax, 5, 5.8, 6, 0.8,
         '9. Hata Analizi\n6 False Positive + 6 False Negative',
         C_EVAL, fontsize=9)
draw_arrow(ax, 5, 5.4, 5, 4.6)

# 10. Bulgular
draw_box(ax, 5, 4.2, 6, 0.8,
         '10. Bulgular\nEksik etiket, lokalizasyon hatası, küçük lezyon zorluğu',
         C_EVAL, fontsize=9)
draw_arrow(ax, 5, 3.8, 5, 3.0)

# 11. Rapor
draw_box(ax, 5, 2.6, 6, 0.8,
         '11. IEEE Formatında Rapor\nLiteratür özeti + Akış şeması + Kodlar',
         C_REPORT, fontsize=9)

# ── LEGEND ───────────────────────────────────────────
legend_items = [
    mpatches.Patch(color=C_DATA,   label='Veri Hazırlığı'),
    mpatches.Patch(color=C_TRAIN,  label='Model Eğitimi'),
    mpatches.Patch(color=C_ABLAT,  label='Ablasyon'),
    mpatches.Patch(color=C_EVAL,   label='Değerlendirme'),
    mpatches.Patch(color=C_REPORT, label='Raporlama'),
]
ax.legend(handles=legend_items, loc='lower right',
          fontsize=9, framealpha=0.8)

ax.set_title('Brain Hemorrhage Detection — Proje Akış Şeması',
             fontsize=13, fontweight='bold', pad=10)

plt.tight_layout()
plt.savefig('flowchart.png', dpi=150, bbox_inches='tight',
            facecolor='#F8F9FA')
plt.close()
print("Akış şeması kaydedildi: flowchart.png")
