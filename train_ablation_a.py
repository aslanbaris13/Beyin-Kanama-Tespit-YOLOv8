from ultralytics import YOLO

model = YOLO("yolov8n.pt")

results = model.train(
    data="/Users/barisaslan/Desktop/Object_Detection/brain hemorrhage detection/data.yaml",
    epochs=50,
    imgsz=960,
    batch=8,
    seed=42,
    patience=10,
    project="runs",
    name="ablation_imgsz960",
    exist_ok=True,
)

print("\n--- Ablasyon A (imgsz=960) Tamamlandı ---")
print("Sonuçlar: runs/ablation_imgsz960/")
#buradaki amacımız ablasyon için sadece imgsz değerini değiştirmek.
