# Run the Chest X-ray PNG processor

```bash
python -m pip install -r requirements.txt
PYTHONPATH=src python -m mlhealth360.processors.chest_xray_png \
  --input ./data/chest_xray_png \
  --output ./outputs/chest_xray_png \
  --report ./reports/chest_xray/per_image_results.csv \
  --summary ./reports/chest_xray/summary.json \
  --package ./outputs/chest_xray_png_results.zip
```
