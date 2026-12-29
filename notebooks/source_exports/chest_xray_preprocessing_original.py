from pathlib import Path
import numpy as np
import pandas as pd
from PIL import Image

input_dir = Path("/content/chest_xray")
output_dir = Path("/content/processed/chest_xray")
output_dir.mkdir(parents=True, exist_ok=True)

report_path = Path("/content/chest_xray_preprocessing_report.csv")
target_size = 512

def preprocess_image(image_path):
    with Image.open(image_path) as img:
        image = img.convert("L")

    image_array = np.asarray(image, dtype=np.float32)
    low, high = np.percentile(image_array, (1, 99))

    if high > low:
        image_array = np.clip(image_array, low, high)
        image_array = (
            (image_array - low) / (high - low) * 255
        ).astype(np.uint8)
    else:
        image_array = np.zeros(image_array.shape, dtype=np.uint8)

    image = Image.fromarray(image_array)
    image.thumbnail(
        (target_size, target_size),
        Image.Resampling.LANCZOS
    )

    canvas = Image.new("L", (target_size, target_size), 0)
    x = (target_size - image.width) // 2
    y = (target_size - image.height) // 2
    canvas.paste(image, (x, y))

    return canvas

records = []

extensions = {".png", ".jpg", ".jpeg", ".bmp", ".tif", ".tiff"}
image_paths = sorted(
    p for p in input_dir.rglob("*")
    if p.is_file() and p.suffix.lower() in extensions
)

for image_path in image_paths:
    try:
        with Image.open(image_path) as original:
            original_width, original_height = original.size

        processed = preprocess_image(image_path)
        output_path = output_dir / f"{image_path.stem}.png"
        processed.save(output_path)

        records.append({
            "input_file": str(image_path),
            "output_file": str(output_path),
            "original_width": original_width,
            "original_height": original_height,
            "output_width": processed.width,
            "output_height": processed.height,
            "status": "done"
        })

    except Exception as e:
        records.append({
            "input_file": str(image_path),
            "output_file": "",
            "original_width": None,
            "original_height": None,
            "output_width": None,
            "output_height": None,
            "status": f"failed: {e}"
        })

pd.DataFrame(records).to_csv(report_path, index=False)

successful = sum(r["status"] == "done" for r in records)
failed = len(records) - successful

print(f"Total input images: {len(image_paths)}")
print(f"Successfully processed: {successful}")
print(f"Failed: {failed}")
print(f"Processed images: {output_dir}")
print(f"Preprocessing report: {report_path}")