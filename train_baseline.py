from ultralytics import YOLO

model = YOLO("yolov8n.pt")

results = model.train(
    data="/Users/barisaslan/Desktop/Object_Detection/brain hemorrhage detection/data.yaml",
    epochs=50,
    imgsz=640,
    batch=16,
    seed=42,
    patience=10,
    project="runs",
    name="baseline",
    exist_ok=True,
)

print("\n--- Baseline Eğitim Tamamlandı ---")
print(f"Sonuçlar: runs/baseline/")
