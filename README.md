

# MLHealth360
## Medical Imaging Preprocessing, Standardization & Quality Control Pipeline

**A modular medical-imaging engineering project for multimodal data ingestion, preprocessing, routing, validation, and reproducible reporting.**

| Project information | Details |
|---|---|
| Project | MLHealth360 |
| Prepared by | Raunak Varma |
| Repository | `pragya-innovation-lab/preprocessing_pipeline` |
| Working branch | `Raunak_Varma` |
| Primary environment | Kaggle Notebooks / Python |
| Project category | Medical Imaging · Image Processing · Data Engineering |
| Development stage | Research and engineering prototype |

---

## 1. Overview

MLHealth360 is a modular medical-imaging preprocessing and quality-control project designed to organize heterogeneous medical-imaging datasets into structured, standardized, and traceable processing workflows.

The project addresses common challenges in medical-imaging data preparation, including inconsistent input formats, modality-specific processing requirements, image standardization, DICOM metadata handling, volumetric reconstruction, data integrity, and automated quality-control reporting.

The system incorporates modality-specific workflows for:

- Brain Computed Tomography (CT)
- Chest Computed Tomography (CT)
- Chest X-ray
- Brain Magnetic Resonance Imaging (MRI)

Its engineering approach combines image-processing operations, medical-image metadata handling, modality-aware processing, validation checks, and structured reporting.

**Project scope:** This repository documents preprocessing, data routing, image standardization, and technical validation. It is not a clinically validated diagnostic system and does not claim automated disease diagnosis.

---

## 2. Project Objectives

The primary objectives are to:

1. Organize heterogeneous medical-imaging datasets through structured ingestion and inventory generation.
2. Support modality-specific preprocessing workflows.
3. Standardize image dimensions and intensity representations where appropriate.
4. Preserve relevant source-image information and medical-image metadata.
5. Reconstruct volumetric CT data from geometrically ordered DICOM slices.
6. Implement technical quality-control and data-integrity checks.
7. Generate processing manifests, validation reports, and reproducibility records.
8. Maintain separation between original inputs, processed outputs, and generated reports.

---

## 3. System Architecture

The project follows a modular processing architecture in which imaging records are inventoried and directed toward modality-specific processing workflows.

```mermaid
flowchart TD
    A[Medical Imaging Datasets] --> B[Data Ingestion]
    B --> C[File Inventory and Metadata Inspection]
    C --> D[Modality Identification and Routing]

    D --> E[Brain CT Processing]
    D --> F[Chest CT Processing]
    D --> G[Chest X-ray Processing]
    D --> H[Brain MRI Validation]

    E --> I[Technical Quality Control]
    F --> I
    G --> I
    H --> I

    I --> J[Processing Manifests]
    I --> K[Validation Reports]
    I --> L[Structured Outputs and Audit Records]
```

### Architecture components

| Component | Responsibility |
|---|---|
| Data ingestion | Discovers and inventories supported image files |
| Metadata inspection | Reads relevant file and imaging metadata |
| Modality routing | Directs records to appropriate processing workflows |
| Image processors | Execute modality-specific image transformations |
| Volume reconstruction | Reconstructs and processes volumetric CT data |
| Quality control | Checks dimensions, image integrity, and processing outputs |
| Reporting | Generates manifests, summaries, and validation reports |

The repository contains modality-specific implementations and research notebooks. The original production orchestration modules are not all present as independent Python package modules; therefore, the repository should not yet be described as a fully integrated production deployment.

---

## 4. Supported Modalities and Recorded Results

The recovered master quality-control dashboard, generated on November 16, 2026, records 750 discovered records, including 748 imaging records and two excluded auxiliary files.

| Modality | Input records | Recorded processing scope | Recorded status |
|---|---:|---|---|
| Brain CT | 67 | Full preprocessing and technical QC | PASS |
| Chest CT | 150 | 3D reconstruction, HU preservation, multi-window QC | PASS |
| Chest X-ray | 39 | 38 PNG images and one CR DICOM image | PASS |
| Brain MRI | 492 | Routing and NIfTI header validation only | ROUTING_AND_HEADER_VALIDATED |
| Auxiliary files | 2 | Excluded from medical-imaging processing | EXCLUDED |
| **Total** | **750** | | |

The recorded dashboard confirms that the three CT/X-ray branches passed their documented preprocessing and QC scope. The Brain MRI branch was limited to routing and header validation.

### 4.1 Brain CT Processing

The Brain CT workflow includes image validation, grayscale standardization, experimental intensity-based masking, and technical quality-control reporting.

**Additional experimental masking results:**

- 67 input JPEG images.
- 67 outputs marked as experimentally processed.
- Input dimensions: 650 × 650.
- Output dimensions: 650 × 650.
- Mask coverage range: approximately 6.91%–36.31%.
- Mean mask coverage: approximately 27.62%.

The experimental approach uses intensity thresholding, connected-component analysis, morphological closing, and contour filling.

**Important validation limitation:** The accompanying before-and-after report explicitly states that the experimental masks have not been anatomically validated. This implementation must not be represented as validated skull stripping or clinically reliable brain segmentation.

A separate CT/mask alignment audit contains 88 readable CT records, 84 readable matching masks, and four CT records without matching masks. Dimensions matched across the 84 available pairs. This establishes dimensional consistency, not segmentation-label correctness.

### 4.2 Chest CT Processing

The Chest CT workflow handles DICOM series reconstruction and volumetric preprocessing.

The recovered production validation covers 150 DICOM slices, including:

- Geometric slice ordering.
- Three-dimensional volume reconstruction.
- Hounsfield Unit (HU) conversion and preservation checks.
- Multi-window image generation.
- NIfTI round-trip validation.
- Geometry and processing QC.

**Additional single-series experiment:**

| Parameter | Recorded result |
|---|---|
| Source DICOM slices | 150 |
| Original slice dimensions | 512 × 512 |
| Original spacing | 0.5429688 × 0.5429688 × 2.0 mm |
| Target spacing | 1.0 × 1.0 × 1.0 mm |
| Resampled volume shape | 300 × 278 × 278 (ZYX) |
| Cropped volume shape | 300 × 265 × 278 (ZYX) |
| Generated output slices | 300 |
| Output dimensions | 512 × 512 pixels |
| Lung window centre | −600 HU |
| Lung window width | 1500 HU |

The experimental workflow additionally applies a threshold-based body-envelope heuristic, cropping, windowing, and normalization.

**Important validation limitation:** The body-envelope masking is heuristic and requires visual inspection. The separate 150-record input mapping audit does not establish a verified one-to-one correspondence between individual source DICOM files and output PNG slices.

### 4.3 Chest X-ray Processing

The Chest X-ray PNG workflow implements:

1. Grayscale conversion.
2. Per-image first-to-99th percentile intensity clipping.
3. Linear intensity normalization to 8-bit values.
4. Aspect-ratio-preserving image resizing.
5. Centered padding to a standardized 512 × 512 canvas.
6. PNG output generation.
7. CSV and JSON processing reports.
8. Reopening and checking saved outputs.

**Additional reproducibility run:**

| Metric | Result |
|---|---:|
| Input PNG images | 38 |
| Successfully processed | 38 |
| Failed | 0 |
| Output dimensions | 512 × 512 |
| Output mode | Grayscale (L) |
| Saved-output verification | PASS |

The recovered CR DICOM workflow is documented separately and includes raw-pixel preservation and DICOM VOI-window preview validation.

### 4.4 Brain MRI Validation

The recovered Brain MRI branch contains 492 NIfTI volumes.

The recorded workflow performs routing and header-level validation, including checks of:

- Image dimensions.
- Voxel spacing.
- Orientation.
- Data type.
- NIfTI header readability.

The documented common header properties are:

| Property | Recorded value |
|---|---|
| Volume dimensions | 182 × 218 × 182 |
| Voxel spacing | 1 × 1 × 1 mm |
| Orientation | RAS |
| Data type | float32 |
| Header validation | 492/492 PASS |

Voxel-level MRI preprocessing was not performed in the recovered final run.

---

## 5. Technology Stack

| Category | Technologies |
|---|---|
| Programming language | Python |
| Image processing | Pillow, OpenCV, NumPy |
| Medical imaging | pydicom, SimpleITK / GDCM, nibabel |
| Numerical processing | SciPy |
| Data management | pandas |
| Visualization | Matplotlib |
| Development environment | Kaggle Notebooks, Jupyter / Google Colab |
| Testing | pytest |
| Version control | Git and GitHub |

The dependency file provides minimum package-version requirements. Exact package versions from the original execution environment were not fully captured, so a fully pinned environment is still a reproducibility improvement to complete.

---

## 6. Repository Structure

```text
preprocessing_pipeline/
│
├── README.md
├── .gitignore
├── requirements.txt
├── GITHUB_UPLOAD.md
├── PUBLIC_GITHUB_WARNING.md
│
├── config/
│   └── recovered_pipeline_config.json
│
├── data/
│   └── raw/
│       ├── DATASET_CATALOG.md
│       └── dataset_manifest.csv
│
├── docs/
│   ├── technical documentation
│   ├── project scope and evidence
│   ├── dataset notices
│   └── recovery documentation
│
├── examples/
│   └── Chest X-ray execution example
│
├── notebooks/
│   ├── MLHealth360_Upgraded_Unified_Preprocessing.ipynb
│   ├── Chest_Xray_Automated_Preprocessing_Colab.ipynb
│   └── source_exports/
│
├── reports/
│   ├── recovered/
│   ├── brain_ct/
│   ├── chest_ct/
│   ├── chest_xray/
│   └── visual_evidence/
│
├── src/
│   └── mlhealth360/
│       ├── processors/
│       │   ├── brain_ct_experimental_masking.py
│       │   ├── chest_ct_single_series_experiment.py
│       │   └── chest_xray_png.py
│       │
│       └── prototypes/
│
└── tests/
    └── test_chest_xray_png.py
```

The raw dataset archives are delivered separately and are not committed to this GitHub repository.

---

## 7. Installation and Execution

### Requirements

- Python 3.10 or later.
- pip.
- Access to the relevant authorized input datasets.
- Sufficient storage and memory for volumetric medical-image processing.

### Install dependencies

```bash
python -m pip install -r requirements.txt
```

### Execute the Chest X-ray PNG processor

From the repository root:

```bash
PYTHONPATH=src python -m mlhealth360.processors.chest_xray_png \
  --input ./data/chest_xray_png \
  --output ./outputs/chest_xray_png \
  --report ./reports/chest_xray/per_image_results.csv \
  --summary ./reports/chest_xray/summary.json \
  --package ./outputs/chest_xray_png_results.zip
```

The processor supports PNG, JPG, JPEG, BMP, TIF, and TIFF inputs.

The Brain CT and Chest CT experiment scripts preserve their original Colab-oriented processing paths. Their input and output path variables must be configured for the target environment before execution.

The unified DICOM notebook is provided as an additional research workflow and should be validated independently before production use.

---

## 8. Quality Assurance and Reproducibility

The project uses technical validation and reporting practices to improve traceability and processing reliability.

Recorded validation activities include:

- Image readability and dimensional checks.
- DICOM metadata and pixel-data inspection.
- Geometric DICOM slice ordering.
- Hounsfield Unit conversion comparisons.
- Volume geometry validation.
- NIfTI round-trip checks.
- Image output reopening and format validation.
- Processing manifests and QC summaries.
- Experimental mask-to-image dimension checks.

The Chest X-ray processor currently has two automated unit tests. These cover standardized output dimensions, grayscale conversion, and handling of constant-intensity images.

The test suite is not a substitute for comprehensive modality-level validation.

---

## 9. Datasets and Data Governance

The project uses several medical-imaging dataset collections. Their archives are maintained separately from the public GitHub source repository.

The dataset catalogue is available at:

`data/raw/DATASET_CATALOG.md`

The dataset manifest records archive names, file counts, sizes, integrity results, and SHA-256 checksums.

Dataset collections represented in the supplied project materials include:

- Brain CT JPEG images.
- NLST Chest CT DICOM series.
- Stony Brook COVID-19 Chest X-ray DICOM.
- JUH Unpaired Brain MR-CT.
- MISTIE/CLEAR Head CT.
- Head CT PNG images with hemorrhage labels.
- Brain Normal/Stroke image collection.
- Chest X-ray PNG images.

### Data-sharing policy

The presence of a dataset in the development workspace does not automatically establish permission for public redistribution.

The supplied NLST and Stony Brook citation files identify CC BY 4.0 terms. Other uploaded datasets do not all include explicit redistribution licences in the supplied materials.

Accordingly:

- Keep raw imaging archives outside the public GitHub repository unless redistribution is authorized.
- Do not publish identifiable or confidential patient information.
- Review dataset-specific terms and attribution requirements.
- Verify that before-and-after medical-image figures can legally be redistributed.
- Keep access-controlled datasets in approved storage.

---

## 10. Current Project Limitations

The following limitations are explicitly recognized:

1. No diagnostic machine-learning model was trained in the recorded project phase.
2. No diagnostic inference or clinical validation was performed.
3. Brain MRI processing in the recovered final dashboard was restricted to routing and header validation.
4. The Brain CT experimental intensity-based masks are not anatomically validated.
5. The Chest CT body-envelope masking approach requires further visual and anatomical validation.
6. The separate Chest CT source-to-output mapping audit remains unconfirmed.
7. The repository does not yet contain all original standalone production orchestration modules.
8. Exact dependency versions and a fully reproducible pinned runtime environment remain to be established.

These limitations distinguish completed engineering validation from experimental processing and future development.

---

## 11. Research and Development Direction

Potential engineering extensions include:

- Completing an integrated package-level orchestration layer.
- Expanding automated tests across all modality-specific processors.
- Improving anatomical mask generation and independent validation.
- Strengthening DICOM-to-output slice traceability.
- Establishing pinned dependency environments.
- Introducing standardized experiment configuration and versioned processing manifests.
- Evaluating performance and robustness on independently authorized datasets.

These are future development directions, not claims of already completed functionality.

---

## 12. Notebook and Project Reference

**Primary Kaggle notebook:**

https://www.kaggle.com/code/raunakvarma31/preprocessin-pipeline-mlhealth360/edit

The notebook may require Kaggle authentication and access to the original datasets.

---

## 13. Disclaimer

MLHealth360 is a medical-imaging preprocessing, routing, and technical quality-control engineering project.

It is intended for research and development purposes. Its outputs are not medical diagnoses, clinical recommendations, or substitutes for review by qualified healthcare professionals.

No claim of diagnostic accuracy, clinical effectiveness, or clinical safety is made.

---

**MLHealth360 — Medical Imaging Preprocessing Pipeline**  
*Structured data. Modality-aware processing. Reproducible technical validation.*
