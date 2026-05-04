from ultralytics import YOLO

model = YOLO("runs/detect/runs/baseline/weights/best.pt")

data = "/Users/barisaslan/Desktop/Object_Detection/brain hemorrhage detection/data.yaml"

for iou in [0.50, 0.70]:
    metrics = model.val(
        data=data,
        iou=iou,
        imgsz=640,
        split="val",
        verbose=False,
    )
    print(f"\nNMS IoU = {iou}")
    print(f"  mAP@0.5      : {metrics.box.map50:.4f}")
    print(f"  mAP@0.5:0.95 : {metrics.box.map:.4f}")
    print(f"  Precision    : {metrics.box.mp:.4f}")
    print(f"  Recall       : {metrics.box.mr:.4f}")
