# Project scope and evidence notes

## Recovered final multimodal dashboard
The recovered 16 November 2026 dashboard records 750 discovered files:
748 in-scope imaging records and 2 excluded auxiliary images. Brain CT (67),
Chest CT (150) and Chest X-ray (39) passed their recorded preprocessing/QC
scopes. Brain MRI (492) was routing/header-validation-only. No diagnostic
model was trained and no clinical validation was performed.

## Additional experiments
- Brain CT JPEG masking: 67/67 marked processed; explicitly not anatomically
  validated.
- Brain CT CT/mask alignment: 88 CT records, 84 matched masks, 4 without
  masks; dimension matching only.
- Chest CT single-series experiment: 150 source DICOM slices resampled to a
  300-slice one-millimetre volume; 300 output slices marked `done`. The
  body-envelope removal is heuristic and requires visual review.
- Chest X-ray PNG: 38/38 output-integrity checks passed; plus one CR DICOM QC
  record in the recovered dashboard.

Do not conflate the additional experiments with the recovered production
dashboard. Each section records its own scope and limitations.
