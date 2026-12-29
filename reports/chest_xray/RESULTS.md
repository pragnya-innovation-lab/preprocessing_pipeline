# Chest X-ray preprocessing results

## PNG branch
- 38 source PNG images.
- A rerun using the portable repository module processed 38/38 with 0 failures.
- Each output reopened with dimensions 512 x 512 and grayscale mode `L`.
- Method: grayscale conversion, per-image 1st-99th percentile scaling,
  aspect-ratio-preserving resize and centered black padding.
- The uploaded workbook and before/after report document sample output.

## CR DICOM branch
The recovered QC report records one CR DICOM image. The original DICOM and
raw pixel array were preserved; the display preview used the DICOM VOI window.
Recovered QC status: PASS.

This is technical preprocessing/integrity reporting, not diagnostic analysis.
