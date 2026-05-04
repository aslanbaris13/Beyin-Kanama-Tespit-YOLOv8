import cv2
import random
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

random.seed(42)

BASE       = Path("brain hemorrhage detection")
IMG_DIR    = BASE / "train" / "images"
LBL_DIR    = BASE / "train" / "labels"
OUT_DIR    = Path("label_gallery")
OUT_DIR.mkdir(exist_ok=True)

CLASS_NAMES = ['EDH', 'IPH', 'IVH', 'SAH', 'SDH']

# Her sınıf için farklı renk (BGR)
COLORS = {
    0: (0,   0,   255),  # EDH - kırmızı
    1: (0,   255, 0  ),  # IPH - yeşil
    2: (255, 0,   0  ),  # IVH - mavi
    3: (0,   255, 255),  # SAH - sarı
    4: (255, 0,   255),  # SDH - mor
}

def draw_boxes(img_path, lbl_path):
    img = cv2.imread(str(img_path))
    h, w = img.shape[:2]

    if lbl_path.exists():
        with open(lbl_path) as f:
            for line in f:
                parts = line.strip().split()
                if len(parts) < 5:
                    continue
                cls = int(parts[0])
                cx, cy, bw, bh = map(float, parts[1:5])

                # YOLO formatı normalize edilmiş → piksel koordinatına çevir
                x1 = int((cx - bw / 2) * w)
                y1 = int((cy - bh / 2) * h)
                x2 = int((cx + bw / 2) * w)
                y2 = int((cy + bh / 2) * h)

                color = COLORS.get(cls, (255, 255, 255))
                cv2.rectangle(img, (x1, y1), (x2, y2), color, 2)
                label = CLASS_NAMES[cls] if cls < len(CLASS_NAMES) else str(cls)
                cv2.putText(img, label, (x1, y1 - 6),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.6, color, 2)
    return img

# 20 rastgele görüntü seç
all_images = sorted(IMG_DIR.glob("*.jpg"))
selected   = random.sample(all_images, min(20, len(all_images)))

# 4x5 galeri oluştur
fig, axes = plt.subplots(4, 5, figsize=(20, 16))
fig.suptitle("Label Doğrulama Galerisi — Brain Hemorrhage Detection", fontsize=16)

for i, ax in enumerate(axes.flat):
    img_path = selected[i]
    lbl_path = LBL_DIR / (img_path.stem + ".txt")
    img = draw_boxes(img_path, lbl_path)
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    ax.imshow(img_rgb)
    ax.set_title(img_path.stem[:20], fontsize=7)
    ax.axis("off")

plt.tight_layout()
out_path = OUT_DIR / "gallery.png"
plt.savefig(out_path, dpi=150, bbox_inches="tight")
plt.close()
print(f"Galeri kaydedildi: {out_path}")

# Her görüntüyü ayrı ayrı da kaydet
for img_path in selected:
    lbl_path = LBL_DIR / (img_path.stem + ".txt")
    img = draw_boxes(img_path, lbl_path)
    cv2.imwrite(str(OUT_DIR / img_path.name), img)

print(f"20 ayrı görüntü de {OUT_DIR}/ klasörüne kaydedildi.")
