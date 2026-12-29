"""
Brain CT intensity-threshold masking experiment from the supplied source.

IMPORTANT: this is a heuristic experimental mask, not validated anatomical
skull stripping or clinically validated segmentation. Edit the source paths
for your environment before execution.
"""

from pathlib import Path
from PIL import Image
import numpy as np
import cv2
import pandas as pd
import shutil
import time

input_dir = Path("/content/brain_ct_dataset/brain ct")
output_root = Path("/content/brain_ct_skull_stripping_experiment")
results_dir = output_root / "processed_images"
masks_dir = output_root / "candidate_masks"

if output_root.exists():
    shutil.rmtree(output_root)

results_dir.mkdir(parents=True, exist_ok=True)
masks_dir.mkdir(parents=True, exist_ok=True)

image_paths = sorted(
    list(input_dir.glob("*.jpg")) +
    list(input_dir.glob("*.JPG"))
)

if not image_paths:
    raise FileNotFoundError(f"No JPG images found in {input_dir}")

records = []
kernel = cv2.getStructuringElement(
    cv2.MORPH_ELLIPSE, (5, 5)
)

for i, image_path in enumerate(image_paths, start=1):
    start = time.time()

    try:
        original = np.array(
            Image.open(image_path).convert("L")
        )

        candidate = (
            (original > 15) & (original < 190)
        ).astype(np.uint8)

        count, labels, stats, _ = cv2.connectedComponentsWithStats(
            candidate, connectivity=8
        )

        if count <= 1:
            raise ValueError("No foreground component detected")

        largest_label = 1 + np.argmax(
            stats[1:, cv2.CC_STAT_AREA]
        )
        mask = (labels == largest_label).astype(np.uint8)

        mask = cv2.morphologyEx(
            mask, cv2.MORPH_CLOSE,
            kernel, iterations=2
        )

        contours, _ = cv2.findContours(
            mask, cv2.RETR_EXTERNAL,
            cv2.CHAIN_APPROX_SIMPLE
        )

        if not contours:
            raise ValueError("No contour found")

        filled_mask = np.zeros_like(mask)
        cv2.drawContours(
            filled_mask, contours, -1,
            1, thickness=cv2.FILLED
        )

        result = original * filled_mask

        mask_path = masks_dir / f"{image_path.stem}_mask.png"
        result_path = results_dir / f"{image_path.stem}_stripped.png"

        Image.fromarray(
            (filled_mask * 255).astype(np.uint8)
        ).save(mask_path)

        Image.fromarray(result.astype(np.uint8)).save(result_path)

        records.append({
            "filename": image_path.name,
            "width": original.shape[1],
            "height": original.shape[0],
            "mask_coverage_percent": round(
                float(filled_mask.mean() * 100), 2
            ),
            "status": "processed_experimental",
            "processing_seconds": round(time.time() - start, 4),
            "mask_path": str(mask_path),
            "result_path": str(result_path),
            "error": ""
        })

        print(f"[{i}/{len(image_paths)}] Processed: {image_path.name}")

    except Exception as exc:
        records.append({
            "filename": image_path.name,
            "width": None,
            "height": None,
            "mask_coverage_percent": None,
            "status": "failed",
            "processing_seconds": round(time.time() - start, 4),
            "mask_path": "",
            "result_path": "",
            "error": str(exc)
        })

report_path = output_root / "preprocessing_manifest.csv"
df = pd.DataFrame(records)
df.to_csv(report_path, index=False)

print("\nTotal images:", len(image_paths))
print("Processed:", int((df["status"] == "processed_experimental").sum()))
print("Failed:", int((df["status"] == "failed").sum()))
print("CSV report:", report_path)

