# MLHealth360 — Medical Imaging Preprocessing Pipeline

**Internship repository package**  
**Prepared for:** Raunak Varma  
**Target repository:** `pragya-innovation-lab/preprocessing_pipeline`  
**Suggested branch:** `raunak-varma`

## Included
- Brain CT experimental masking source and validation reports.
- Chest CT single-series preprocessing source, settings, summary and output-slice report.
- Chest X-ray PNG preprocessing module, Colab notebook, workbook and measured report.
- Unified DICOM-first research notebook.
- Recovered final multimodal QC dashboard and configuration snapshot.
- Before/after report PDFs and figures.
- Technical documentation, test file and GitHub upload instructions.

## Main recovered multimodal dashboard
The recovered dashboard dated 16 November 2026 records 750 discovered files:
748 imaging records and 2 excluded auxiliary files.

| Modality | Count | Recorded scope | Status |
|---|---:|---|---|
| Brain CT | 67 | Full preprocessing and QC | PASS |
| Chest CT | 150 | 3D reconstruction, HU preservation, multi-window QC | PASS |
| Chest X-ray | 39 | 38 PNG + 1 CR DICOM preprocessing and QC | PASS |
| Brain MRI | 492 | Routing and header validation only | ROUTING_AND_HEADER_VALIDATED |
| Auxiliary | 2 | Excluded | EXCLUDED |

No diagnostic model was trained and no clinical validation was performed.

## Additional code and experiment reports
**Brain CT experimental masking:** 67/67 images marked processed by an
intensity-threshold/connected-component heuristic. Its before/after report
explicitly states that the masks are not anatomically validated. Do not call
this validated skull stripping.

**Brain CT CT/mask audit:** 88 CT records readable; 84 had readable matching
masks and 4 had no matching mask. Dimensions matched for all 84 available
pairs. This is a pairing/dimension check, not label-quality validation.

**Chest CT experiment:** 150 source DICOM slices resampled to a 300-slice
volume at 1.0 mm spacing; 300 output slices are marked `done`, each 512x512.
The body-envelope mask is heuristic and requires visual review. A separate
150-row input mapping report marks all entries
`processed_series_only_mapping_unconfirmed`; it does not establish a
one-to-one source-to-output mapping.

**Chest X-ray PNG:** 38 source images processed successfully with 0 failures
in the repository rerun. Every output was reopened and checked at 512x512
grayscale. The recovered CR DICOM QC is documented separately.

## Run Chest X-ray PNG processing
```bash
python -m pip install -r requirements.txt
PYTHONPATH=src python -m mlhealth360.processors.chest_xray_png \
  --input ./data/chest_xray_png \
  --output ./outputs/chest_xray_png \
  --report ./reports/chest_xray/per_image_results.csv \
  --summary ./reports/chest_xray/summary.json \
  --package ./outputs/chest_xray_png_results.zip
```

## Kaggle notebook
[MLHealth360 Kaggle notebook](https://www.kaggle.com/code/raunakvarma31/notebook5b7538b8c9/edit)

## Data governance
Raw DICOM/NIfTI/JPEG datasets and generated pixel-level processed slice
folders are excluded. Before publishing visual evidence PDFs, verify that
the source dataset licences and organisational rules permit redistribution
of the scan images. See `docs/DATASET_AND_VISUAL_EVIDENCE_NOTICE.md`.

This is preprocessing, routing and technical QC documentation, not a
clinical diagnostic system.


## Raw datasets included in this full bundle

Eight distinct uploaded dataset archives are stored under `data/raw/`. See `data/raw/DATASET_CATALOG.md` and `data/raw/dataset_manifest.csv` for contents, file counts, sizes, SHA-256 checksums and licence notes. Duplicate uploads were removed. **Do not upload the raw dataset archives to a public GitHub repository until redistribution rights are confirmed.** See `PUBLIC_GITHUB_WARNING.md`.


## Downloading the raw datasets

The main project ZIP is intentionally small. Raw dataset archives are provided separately in numbered dataset packs. Extract each dataset pack into the directory containing this project folder; the internal paths will populate `data/raw/`. Use `data/raw/DATASET_CATALOG.md` for contents and sharing restrictions.
