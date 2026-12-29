# Brain CT experiments and validation results

## A. 67-image experimental intensity-based masking
- 67 input JPEG images.
- All inputs were 650 x 650 grayscale.
- 67 results marked `processed_experimental`.
- Output dimensions were 650 x 650.
- Mask coverage ranged from 6.91% to 36.31%; mean 27.62%.
- The 67-page before/after PDF explicitly states that the results are not anatomically validated.

The supplied script thresholds pixel values between 15 and 190, selects the
largest connected component, applies morphological closing with a 5x5
elliptical kernel, fills external contours, and applies the resulting mask.
This is an exploratory image-processing heuristic, not validated skull
stripping or anatomical segmentation.

## B. 88-record CT/mask pairing and dimension audit
- 88 CT images readable.
- 84 corresponding masks readable and matched.
- 4 CT records without matching masks.
- All 84 matched CT/mask pairs have matching dimensions.
- Status `matched_dimensions_review_labels` does not establish label
  correctness or segmentation quality.

The CSV uses anonymized case keys and omits original filenames and numeric IDs.
