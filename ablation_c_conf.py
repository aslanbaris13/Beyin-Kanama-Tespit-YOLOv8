from ultralytics import YOLO

model = YOLO("runs/detect/runs/baseline/weights/best.pt")

data = "/Users/barisaslan/Desktop/Object_Detection/brain hemorrhage detection/data.yaml"

conf_values = [0.001, 0.01, 0.05, 0.1, 0.2]

print(f"{'Conf':>6}  {'Precision':>10}  {'Recall':>8}  {'F1':>8}  {'mAP@0.5':>8}")
print("-" * 55)

best_f1 = 0
best_conf = 0

for conf in conf_values:
    metrics = model.val(
        data=data,
        conf=conf,
        iou=0.50,
        imgsz=640,
        split="val",
        verbose=False,
    )
    p = metrics.box.mp
    r = metrics.box.mr
    f1 = 2 * p * r / (p + r) if (p + r) > 0 else 0
    map50 = metrics.box.map50

    print(f"{conf:>6}  {p:>10.4f}  {r:>8.4f}  {f1:>8.4f}  {map50:>8.4f}")

    if f1 > best_f1:
        best_f1 = f1
        best_conf = conf

print(f"\nEn iyi F1 = {best_f1:.4f} → conf = {best_conf}")
