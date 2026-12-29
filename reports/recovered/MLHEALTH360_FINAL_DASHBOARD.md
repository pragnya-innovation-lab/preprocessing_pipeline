# MLHealth360 — Master QC Dashboard

Generated: 2026-11-16T18:14:00.162119+00:00

## Dataset overview

- Total records: 750
- Imaging files: 748
- Excluded auxiliary files: 2

## Modality results

| Modality | Input files | Status | Scope |
|---|---:|---|---|
| Brain CT | 67 | PASS | Full preprocessing and QC |
| Chest CT | 150 | PASS | 3D reconstruction, HU preservation, multi-window QC |
| Chest X-ray | 39 | PASS | PNG and CR DICOM preprocessing and QC |
| Brain MRI | 492 | ROUTING_AND_HEADER_VALIDATED | Routing and header validation only |
| Auxiliary non-image data | 2 | EXCLUDED | Excluded from medical-image processing |

## Technical validation

- Brain CT: PASS
- Chest CT: PASS
- Chest X-ray: PASS
- Brain MRI header validation: PASS

## Limitations

- No diagnostic ML model has been trained in this pipeline stage.
- No clinical validation has been performed.
- Brain MRI is a routing/header-validation-only branch.
- Existing Chest CT dataset is identified as NLST-LSS Chest CT; CTA status is not established.
