# MLHealth360 — Project Architecture

## Central routing layer
All supported source files are discovered, inventoried and dispatched
to modality-specific processing branches.

## Branch 1 — Brain CT
Input: 67 JPEG images.
Scope: Image validation, standardization, quality assessment and QC.

## Branch 2 — Chest CT
Input: 150 DICOM slices.
Scope: 3D reconstruction, HU preservation, multi-window processing
and volumetric quality control.

Dataset classification: NLST-LSS Chest CT.
CTA status: Not established from the currently validated metadata.

## Branch 3 — Chest X-ray
Input: 38 PNG images and 1 CR DICOM image.
Scope: Separate PNG and CR processing pathways, pixel preservation,
display processing and quality control.

## Branch 4 — Brain MRI
Input: 492 NIfTI volumes.
Scope: Automated routing and header validation only.
No additional MRI preprocessing is planned.

## Central reporting
Master manifest, processing logs, modality QC reports,
manual-review queues and recovery checkpoints.

## Data integrity
Original input data remains unchanged. Processed images,
metadata and validation reports are stored separately.

## Deployment limitation
The current implementation is a preprocessing and routing system.
Diagnostic model training and clinical validation are separate
future development stages.