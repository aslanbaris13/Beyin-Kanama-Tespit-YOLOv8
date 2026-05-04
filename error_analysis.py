import cv2
import numpy as np
from pathlib import Path
from ultralytics import YOLO

MODEL_PATH = "runs/detect/runs/baseline/weights/best.pt"
CONF       = 0.05
IOU_THRESH = 0.5

CLASS_NAMES = ['EDH', 'IPH', 'IVH', 'SAH', 'SDH']

OUT_FP = Path("error_analysis/false_positives")
OUT_FN = Path("error_analysis/false_negatives")
OUT_FP.mkdir(parents=True, exist_ok=True)
OUT_FN.mkdir(parents=True, exist_ok=True)

model = YOLO(MODEL_PATH)

# Önce valid, yetmezse test setine de bak
SPLITS = [
    (Path("brain hemorrhage detection/valid/images"),
     Path("brain hemorrhage detection/valid/labels")),
    (Path("brain hemorrhage detection/test/images"),
     Path("brain hemorrhage detection/test/labels")),
]


def load_gt(lbl_path, w, h):
    boxes = []
    if lbl_path.exists():
        for line in lbl_path.read_text().strip().splitlines():
            parts = line.split()
            if len(parts) < 5:
                continue
            cls = int(parts[0])
            cx, cy, bw, bh = map(float, parts[1:5])
            x1 = int((cx - bw / 2) * w)
            y1 = int((cy - bh / 2) * h)
            x2 = int((cx + bw / 2) * w)
            y2 = int((cy + bh / 2) * h)
            boxes.append((cls, x1, y1, x2, y2))
    return boxes


def iou(a, b):
    ix1 = max(a[0], b[0]); iy1 = max(a[1], b[1])
    ix2 = min(a[2], b[2]); iy2 = min(a[3], b[3])
    inter = max(0, ix2 - ix1) * max(0, iy2 - iy1)
    area_a = (a[2]-a[0]) * (a[3]-a[1])
    area_b = (b[2]-b[0]) * (b[3]-b[1])
    union = area_a + area_b - inter
    return inter / union if union > 0 else 0


def draw_box(img, x1, y1, x2, y2, label, color):
    cv2.rectangle(img, (x1, y1), (x2, y2), color, 2)
    cv2.putText(img, label, (x1, max(y1-6, 10)),
                cv2.FONT_HERSHEY_SIMPLEX, 0.55, color, 2)


fp_saved = fn_saved = 0

for img_dir, lbl_dir in SPLITS:
    for img_path in sorted(img_dir.glob("*.jpg")):
        if fp_saved >= 6 and fn_saved >= 6:
            break

        img = cv2.imread(str(img_path))
        h, w = img.shape[:2]
        lbl_path = lbl_dir / (img_path.stem + ".txt")

        gt_boxes   = load_gt(lbl_path, w, h)
        results    = model.predict(img_path, conf=CONF, iou=IOU_THRESH, verbose=False)
        pred_boxes = []
        for box in results[0].boxes:
            cls = int(box.cls)
            x1, y1, x2, y2 = map(int, box.xyxy[0])
            pred_boxes.append((cls, x1, y1, x2, y2))

        # FP: görüntü başına — o görüntüdeki tüm FP'leri birlikte göster
        if fp_saved < 6:
            fp_preds = [p for p in pred_boxes
                        if not any(iou(p[1:], gt[1:]) >= IOU_THRESH for gt in gt_boxes)]
            if fp_preds:
                vis = img.copy()
                for gt in gt_boxes:
                    draw_box(vis, gt[1], gt[2], gt[3], gt[4],
                             f"GT:{CLASS_NAMES[gt[0]]}", (0, 255, 0))
                for p in fp_preds:
                    draw_box(vis, p[1], p[2], p[3], p[4],
                             f"FP:{CLASS_NAMES[p[0]]}", (0, 0, 255))
                cv2.imwrite(str(OUT_FP / f"fp_{fp_saved+1}_{img_path.name}"), vis)
                fp_saved += 1

        # FN: görüntü başına — o görüntüdeki tüm FN'leri birlikte göster
        if fn_saved < 6:
            fn_gts = [gt for gt in gt_boxes
                      if not any(iou(gt[1:], p[1:]) >= IOU_THRESH for p in pred_boxes)]
            if fn_gts:
                vis = img.copy()
                for p in pred_boxes:
                    draw_box(vis, p[1], p[2], p[3], p[4],
                             f"Pred:{CLASS_NAMES[p[0]]}", (255, 165, 0))
                for gt in fn_gts:
                    draw_box(vis, gt[1], gt[2], gt[3], gt[4],
                             f"FN:{CLASS_NAMES[gt[0]]}", (255, 0, 255))
                cv2.imwrite(str(OUT_FN / f"fn_{fn_saved+1}_{img_path.name}"), vis)
                fn_saved += 1

    if fp_saved >= 6 and fn_saved >= 6:
        break

print(f"False Positive: {fp_saved}/6")
print(f"False Negative: {fn_saved}/6")
