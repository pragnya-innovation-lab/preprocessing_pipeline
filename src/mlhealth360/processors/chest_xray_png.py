"""Chest X-ray PNG preprocessing from the uploaded MLHealth360 notebook.

Grayscale conversion -> per-image 1st/99th percentile clipping and scaling ->
aspect-ratio-preserving resize -> centered black padding -> 512x512 grayscale PNG.
Each output is reopened for basic technical integrity checks. No diagnostic inference.
"""
from __future__ import annotations
import argparse, csv, json, logging, zipfile
from pathlib import Path
import numpy as np
from PIL import Image

SUPPORTED_EXTENSIONS = {".png", ".jpg", ".jpeg", ".bmp", ".tif", ".tiff"}
DEFAULT_TARGET_SIZE = 512

def preprocess_image(image_path: Path, target_size: int = DEFAULT_TARGET_SIZE):
    with Image.open(image_path) as source:
        image = source.convert("L")
    arr = np.asarray(image, dtype=np.float32)
    p1, p99 = np.percentile(arr, (1, 99))
    if p99 > p1:
        arr = np.clip(arr, p1, p99)
        arr = ((arr - p1) / (p99 - p1) * 255).astype(np.uint8)
    else:
        arr = np.zeros(arr.shape, dtype=np.uint8)
    resized = Image.fromarray(arr)
    resized.thumbnail((target_size, target_size), Image.Resampling.LANCZOS)
    canvas = Image.new("L", (target_size, target_size), 0)
    canvas.paste(resized, ((target_size-resized.width)//2, (target_size-resized.height)//2))
    return canvas, {
        "original_width": int(image.width), "original_height": int(image.height),
        "resized_content_width": int(resized.width), "resized_content_height": int(resized.height),
        "output_width": int(target_size), "output_height": int(target_size), "output_mode": "L",
        "p1_intensity": float(p1), "p99_intensity": float(p99)
    }

def process_directory(input_dir: Path, output_dir: Path, report_csv: Path, target_size: int = 512):
    input_dir, output_dir, report_csv = Path(input_dir), Path(output_dir), Path(report_csv)
    output_dir.mkdir(parents=True, exist_ok=True)
    report_csv.parent.mkdir(parents=True, exist_ok=True)
    paths = sorted(p for p in input_dir.rglob("*") if p.is_file() and p.suffix.lower() in SUPPORTED_EXTENSIONS)
    rows = []
    for source in paths:
        rel = source.relative_to(input_dir)
        output = output_dir / rel.parent / f"{rel.stem}.png"
        output.parent.mkdir(parents=True, exist_ok=True)
        try:
            with Image.open(source) as original:
                ow, oh = original.size
            result, meta = preprocess_image(source, target_size)
            result.save(output, format="PNG")
            with Image.open(output) as check:
                ok = check.size == (target_size, target_size) and check.mode == "L"
            rows.append({
                "input_file": str(rel).replace("\\\\", "/"),
                "output_file": str(output.relative_to(output_dir)).replace("\\\\", "/"),
                "original_width": ow, "original_height": oh, **meta,
                "qc_pass": bool(ok), "status": "PASS" if ok else "FAIL",
                "error": "" if ok else "Output dimensions/mode check failed"
            })
        except Exception as exc:
            logging.exception("Failed image: %s", source)
            rows.append({
                "input_file": str(rel).replace("\\\\", "/"), "output_file": "",
                "original_width": None, "original_height": None,
                "resized_content_width": None, "resized_content_height": None,
                "output_width": None, "output_height": None, "output_mode": "",
                "p1_intensity": None, "p99_intensity": None, "qc_pass": False,
                "status": "FAIL", "error": f"{type(exc).__name__}: {exc}"
            })
    fields = [
        "input_file", "output_file", "original_width", "original_height",
        "resized_content_width", "resized_content_height", "output_width", "output_height",
        "output_mode", "p1_intensity", "p99_intensity", "qc_pass", "status", "error"
    ]
    with report_csv.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields); w.writeheader(); w.writerows(rows)
    return rows

def write_summary(rows, path: Path, size: int):
    summary = {
        "modality": "Chest X-ray PNG", "files_discovered": len(rows),
        "processed_successfully": sum(x["status"] == "PASS" for x in rows),
        "failed": sum(x["status"] == "FAIL" for x in rows),
        "target_shape": [size, size], "target_mode": "L",
        "intensity_scaling": "Per-image 1st-99th percentile clipping and linear mapping to uint8 [0,255]",
        "geometry": "Aspect-ratio-preserving resize, centered black padding, no crop",
        "output_reopen_qc": "Saved outputs reopened and checked for target dimensions and grayscale mode",
        "clinical_interpretation": False,
        "status": "PASS" if rows and all(x["status"] == "PASS" for x in rows) else "FAIL"
    }
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_text(json.dumps(summary, indent=2), encoding="utf-8")
    return summary

def package_results(output_dir, report_csv, summary_json, package_zip):
    with zipfile.ZipFile(package_zip, "w", compression=zipfile.ZIP_DEFLATED) as z:
        for p in sorted(Path(output_dir).rglob("*.png")):
            z.write(p, arcname=f"processed/chest_xray/{p.relative_to(output_dir)}")
        z.write(report_csv, arcname=f"reports/{Path(report_csv).name}")
        z.write(summary_json, arcname=f"reports/{Path(summary_json).name}")

def main():
    parser = argparse.ArgumentParser(description="Preprocess chest X-ray PNG/JPG images.")
    parser.add_argument("--input", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--report", required=True, type=Path)
    parser.add_argument("--summary", required=True, type=Path)
    parser.add_argument("--package", required=True, type=Path)
    parser.add_argument("--size", type=int, default=512)
    args = parser.parse_args()
    rows = process_directory(args.input, args.output, args.report, args.size)
    summary = write_summary(rows, args.summary, args.size)
    package_results(args.output, args.report, args.summary, args.package)
    print(json.dumps(summary, indent=2))
    return 0 if summary["status"] == "PASS" else 1

if __name__ == "__main__":
    raise SystemExit(main())
