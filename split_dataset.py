import shutil
import random
from pathlib import Path

random.seed(42)

BASE = Path("brain hemorrhage detection")
TRAIN_IMG = BASE / "train" / "images"
TRAIN_LBL = BASE / "train" / "labels"

images = sorted(TRAIN_IMG.glob("*.jpg"))
random.shuffle(images)

n = len(images)
n_valid = int(n * 0.10)
n_test  = int(n * 0.10)

# Train'den çıkarılacaklar: son %20'si
to_valid = images[-(n_valid + n_test):-n_test]
to_test  = images[-n_test:]

for split, files in [("valid", to_valid), ("test", to_test)]:
    img_dir = BASE / split / "images"
    lbl_dir = BASE / split / "labels"
    img_dir.mkdir(parents=True, exist_ok=True)
    lbl_dir.mkdir(parents=True, exist_ok=True)

    for img_path in files:
        lbl_path = TRAIN_LBL / (img_path.stem + ".txt")
        shutil.move(str(img_path), img_dir / img_path.name)
        if lbl_path.exists():
            shutil.move(str(lbl_path), lbl_dir / lbl_path.name)

# Sayım
for split in ["train", "valid", "test"]:
    count = len(list((BASE / split / "images").glob("*.jpg")))
    print(f"{split:6s}: {count} görüntü")
