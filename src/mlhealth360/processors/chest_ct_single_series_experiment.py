"""
Chest CT single-series preprocessing experiment from the supplied source.

Pipeline: read -> GDCM order -> LPS reorientation -> 1mm isotropic resampling
-> per-slice body-envelope heuristic -> crop -> lung window -> normalization
-> 512x512 PNG exports.

The body-envelope heuristic requires visual QC. No clinical validation or
lung segmentation is claimed. Edit the source paths before execution.
"""
# Install separately: pip install SimpleITK pydicom scipy pandas matplotlib pillow

from pathlib import Path
import json
import logging
import numpy as np
import pandas as pd
import pydicom
import SimpleITK as sitk
import matplotlib.pyplot as plt
from scipy import ndimage
from PIL import Image

INPUT = Path("/content/chest_ct")
OUT = Path("/content/processed/chest_ct")
SLICE_DIR = OUT / "slices"
SLICE_DIR.mkdir(parents=True, exist_ok=True)

REPORT = Path("/content/chest_ct_preprocessing_report.csv")
SETTINGS = Path("/content/chest_ct_settings.json")
SUMMARY = Path("/content/chest_ct_summary.json")
LOG = Path("/content/chest_ct_processing.log")
FIGURE = Path("/content/chest_ct_before_after_comparison.png")

TARGET_SPACING = (1.0, 1.0, 1.0)
TARGET_SIZE = 512
WINDOW_CENTER = -600
WINDOW_WIDTH = 1500
CROP_PADDING_MM = 10

logging.basicConfig(
    filename=str(LOG),
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
    force=True
)

settings = {
    "pipeline": [
        "read", "sort", "reorient", "resample",
        "remove_bed", "lung_window", "crop", "normalize"
    ],
    "target_spacing_mm_xyz": list(TARGET_SPACING),
    "lung_window_center_HU": WINDOW_CENTER,
    "lung_window_width_HU": WINDOW_WIDTH,
    "crop_padding_mm": CROP_PADDING_MM,
    "output_size_px": [TARGET_SIZE, TARGET_SIZE],
    "bed_removal": "2D body-envelope heuristic; requires visual review",
    "note": "No clinical validation or lung segmentation performed"
}

SETTINGS.write_text(json.dumps(settings, indent=2))

if not INPUT.exists():
    raise FileNotFoundError(f"Input folder missing: {INPUT}")

inventory, errors = [], []
series_groups = {}

for path in INPUT.rglob("*"):
    if not path.is_file():
        continue

    try:
        ds = pydicom.dcmread(str(path))
        is_ct = getattr(ds, "Modality", "") == "CT"
        has_pixels = hasattr(ds, "PixelData")

        inventory.append({
            "file": str(path),
            "readable_dicom": True,
            "modality": getattr(ds, "Modality", ""),
            "has_pixel_data": has_pixels,
            "study_uid": str(getattr(ds, "StudyInstanceUID", "")),
            "series_uid": str(getattr(ds, "SeriesInstanceUID", "")),
            "body_part": str(getattr(ds, "BodyPartExamined", "")),
            "study_description": str(getattr(ds, "StudyDescription", "")),
            "series_description": str(getattr(ds, "SeriesDescription", "")),
            "rows": getattr(ds, "Rows", None),
            "columns": getattr(ds, "Columns", None),
            "status": "candidate" if is_ct and has_pixels else "skipped"
        })

        if is_ct and has_pixels:
            key = (
                str(getattr(ds, "StudyInstanceUID", "")),
                str(getattr(ds, "SeriesInstanceUID", ""))
            )
            series_groups.setdefault(key, []).append(path)

    except Exception as e:
        errors.append({"file": str(path), "error": str(e)})
        inventory.append({
            "file": str(path),
            "readable_dicom": False,
            "status": "set_aside",
            "error": str(e)
        })

pd.DataFrame(inventory).to_csv(
    "/content/chest_ct_files_list.csv", index=False
)

if not series_groups:
    raise RuntimeError("No CT series with readable pixel data found.")

selected_key = max(series_groups, key=lambda k: len(series_groups[k]))
selected_paths = series_groups[selected_key]

print("CT files found:", sum(map(len, series_groups.values())))
print("Series found:", len(series_groups))
print("Selected series slices:", len(selected_paths))
print("Selected Series UID:", selected_key[1])

scan_rows = []

for key, paths in series_groups.items():
    ds = pydicom.dcmread(str(paths[0]), stop_before_pixels=True)
    scan_rows.append({
        "study_uid": key[0],
        "series_uid": key[1],
        "slice_count": len(paths),
        "body_part_label": getattr(ds, "BodyPartExamined", ""),
        "study_description": getattr(ds, "StudyDescription", ""),
        "series_description": getattr(ds, "SeriesDescription", ""),
        "status": "candidate; body part/series suitability needs review"
    })

pd.DataFrame(scan_rows).to_csv(
    "/content/chest_ct_scans_list.csv", index=False
)

file_names = sitk.ImageSeriesReader.GetGDCMSeriesFileNames(
    str(INPUT), selected_key[1]
)

if not file_names:
    raise RuntimeError(
        "SimpleITK could not order this series. Check the series metadata."
    )

reader = sitk.ImageSeriesReader()
reader.SetFileNames(file_names)
volume = reader.Execute()

original_size = list(volume.GetSize())
original_spacing = list(volume.GetSpacing())

volume = sitk.DICOMOrient(volume, "LPS")

old_size = volume.GetSize()
old_spacing = volume.GetSpacing()

new_size = [
    max(
        1,
        int(round(
            old_size[i] * old_spacing[i] / TARGET_SPACING[i]
        ))
    )
    for i in range(3)
]

resampler = sitk.ResampleImageFilter()
resampler.SetSize(new_size)
resampler.SetOutputSpacing(TARGET_SPACING)
resampler.SetOutputOrigin(volume.GetOrigin())
resampler.SetOutputDirection(volume.GetDirection())
resampler.SetTransform(sitk.Transform(3, sitk.sitkIdentity))
resampler.SetInterpolator(sitk.sitkLinear)
resampler.SetDefaultPixelValue(-1000)
resampler.SetOutputPixelType(sitk.sitkFloat32)

volume = resampler.Execute(volume)
hu = sitk.GetArrayFromImage(volume).astype(np.float32)

cleaned = hu.copy()
masks = []

for z in range(hu.shape[0]):
    image = hu[z]
    candidate = image > -500

    candidate = ndimage.binary_closing(
        candidate,
        structure=np.ones((21, 21), dtype=bool)
    )

    labels, count = ndimage.label(candidate)

    if count == 0:
        masks.append(np.zeros_like(candidate, dtype=bool))
        continue

    sizes = np.bincount(labels.ravel())
    sizes[0] = 0
    mask = labels == int(np.argmax(sizes))
    mask = ndimage.binary_fill_holes(mask)

    masks.append(mask)

body_mask = np.stack(masks)

if not body_mask.any():
    raise RuntimeError(
        "Body mask is empty; set this series aside for review."
    )

cleaned[~body_mask] = -1000

coords = np.where(body_mask)
pad = int(round(CROP_PADDING_MM / TARGET_SPACING[0]))

z0 = max(0, int(coords[0].min()) - pad)
z1 = min(cleaned.shape[0], int(coords[0].max()) + pad + 1)
y0 = max(0, int(coords[1].min()) - pad)
y1 = min(cleaned.shape[1], int(coords[1].max()) + pad + 1)
x0 = max(0, int(coords[2].min()) - pad)
x1 = min(cleaned.shape[2], int(coords[2].max()) + pad + 1)

cropped = cleaned[z0:z1, y0:y1, x0:x1]

low = WINDOW_CENTER - WINDOW_WIDTH / 2
high = WINDOW_CENTER + WINDOW_WIDTH / 2

windowed = np.clip(cropped, low, high)
normalized = ((windowed - low) / (high - low)).astype(np.float32)

def fit_square(array, size=512):
    img = Image.fromarray(
        np.round(array * 255).astype(np.uint8)
    )
    img.thumbnail((size, size), Image.Resampling.BILINEAR)

    canvas = Image.new("L", (size, size), 0)
    canvas.paste(
        img,
        ((size - img.width) // 2, (size - img.height) // 2)
    )

    return np.asarray(canvas)

for p in SLICE_DIR.glob("*.png"):
    p.unlink()

records = []

for z in range(normalized.shape[0]):
    out_image = fit_square(normalized[z], TARGET_SIZE)
    name = f"slice_{z + 1:04d}.png"
    Image.fromarray(out_image).save(SLICE_DIR / name)

    records.append({
        "output_index": z + 1,
        "output_file": name,
        "study_uid": selected_key[0],
        "series_uid": selected_key[1],
        "original_slice_count": len(selected_paths),
        "original_size_xyz": str(original_size),
        "original_spacing_xyz_mm": str(original_spacing),
        "resampled_spacing_xyz_mm": str(TARGET_SPACING),
        "crop_bounds_zyx": str((z0, z1, y0, y1, x0, x1)),
        "lung_window_center_HU": WINDOW_CENTER,
        "lung_window_width_HU": WINDOW_WIDTH,
        "output_height": TARGET_SIZE,
        "output_width": TARGET_SIZE,
        "status": "done"
    })

pd.DataFrame(records).to_csv(REPORT, index=False)

mid = hu.shape[0] // 2
cropped_mid = min(
    max(mid - z0, 0),
    normalized.shape[0] - 1
)

fig, axes = plt.subplots(1, 3, figsize=(15, 5))

axes[0].imshow(hu[mid], cmap="gray", vmin=-1000, vmax=400)
axes[0].set_title("Original CT (HU)")

axes[1].imshow(cleaned[mid], cmap="gray", vmin=-1000, vmax=400)
axes[1].set_title("Estimated bed/outside removal")

axes[2].imshow(
    normalized[cropped_mid],
    cmap="gray",
    vmin=0,
    vmax=1
)
axes[2].set_title("Cropped + lung window + normalize")

for ax in axes:
    ax.axis("off")

plt.tight_layout()
plt.savefig(FIGURE, dpi=300, bbox_inches="tight")
plt.show()

summary = {
    "input_ct_files": sum(map(len, series_groups.values())),
    "series_found": len(series_groups),
    "selected_series_files": len(selected_paths),
    "original_size_xyz": original_size,
    "original_spacing_xyz_mm": original_spacing,
    "resampled_volume_shape_zyx": list(hu.shape),
    "cropped_volume_shape_zyx": list(cropped.shape),
    "processed_slices": len(records),
    "files_set_aside": len(errors),
    "quality_control_required": True,
    "warning": (
        "Body-envelope removal is heuristic. Inspect the comparison "
        "figure for removed anatomy or retained bed before acceptance."
    )
}

SUMMARY.write_text(json.dumps(summary, indent=2))
logging.info("Pipeline completed: %s", json.dumps(summary))

print("\nPIPELINE RUN FINISHED")
print(json.dumps(summary, indent=2))
print("\nReport:", REPORT)
print("Figure:", FIGURE)
print("Settings:", SETTINGS)
print("Summary:", SUMMARY)
print("Log:", LOG)
