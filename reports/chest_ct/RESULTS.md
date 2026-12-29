# Chest CT preprocessing experiment results

The supplied evidence archive reports one NLST-LSS Chest CT series:
- 150 source DICOM slices.
- Original dimensions: 512 x 512 x 150 (XYZ).
- Original spacing: 0.5429688 x 0.5429688 x 2.0 mm (XYZ).
- Target spacing: 1.0 x 1.0 x 1.0 mm.
- Resampled array shape: 300 x 278 x 278 (ZYX).
- Cropped array shape: 300 x 265 x 278 (ZYX).
- 300 output slice PNGs, each 512 x 512.
- Per-output report: 300 rows marked `done`.
- One unreadable/non-DICOM file in the input directory was set aside.

The experiment applies a threshold/body-envelope heuristic, crop with 10 mm
padding, lung window (centre -600 HU, width 1500 HU), normalization and
512 x 512 output resizing. The settings state that the body-envelope
heuristic requires visual review and that no clinical validation or lung
segmentation was performed.

## Separate 150-row input mapping audit
`input_slice_mapping_audit.csv` is a different file: all 150 input rows have
status `processed_series_only_mapping_unconfirmed`; individual
`processed_filename` and processed-intensity columns are empty. It does not
establish a one-to-one per-input DICOM-to-output mapping. The 300-row
`per_output_slice_report.csv` is the evidence for the generated output slice set.
