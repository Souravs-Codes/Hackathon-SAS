import os
from PIL import Image

input_dir = "images"   # change if needed
output_dir = "images_clean"
os.makedirs(output_dir, exist_ok=True)

for filename in os.listdir(input_dir):
    if filename.lower().endswith((".jpg", ".jpeg", ".png", ".webp")):
        try:
            path = os.path.join(input_dir, filename)
            img = Image.open(path).convert("RGB")   # Force RGB
            img = img.resize((500, 500))            # Resize for consistency
            save_path = os.path.join(output_dir, os.path.splitext(filename)[0] + ".jpg")
            img.save(save_path, "JPEG")
            print(f"[OK] Cleaned and saved: {save_path}")
        except Exception as e:
            print(f"[ERROR] Could not process {filename}: {e}")
