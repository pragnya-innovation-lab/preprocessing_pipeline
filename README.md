

<div align="center">

# MLHealth360

### Medical Imaging Preprocessing & Quality-Control Pipeline

**A modular engineering workflow for multimodal medical-image ingestion, modality-aware preprocessing, technical validation, and reproducible reporting.**

| Project | Repository | Working branch |
|:--|:--|:--|
| MLHealth360 | `pragya-innovation-lab/preprocessing_pipeline` | `Raunak_Varma` |

</div>

---

## Project at a glance

MLHealth360 is a medical-imaging data-engineering project focused on preparing heterogeneous imaging data for downstream research workflows. It brings together file inventory, modality-specific processing, DICOM handling, image standardization, volumetric reconstruction, technical quality checks, and structured reporting.

The repository contains reusable modality-specific Python code, research notebooks, recovered validation evidence, experiment reports, and execution examples.

> **Scope statement:** MLHealth360 is a preprocessing and technical-QC project. It is not a diagnostic product, does not provide clinical interpretation, and has not undergone clinical validation.

## Contents

- [Objectives](#objectives)
- [Architecture](#architecture)
- [Modality coverage](#modality-coverage)
- [Recorded results](#recorded-results)
- [Implementation details](#implementation-details)
- [Repository layout](#repository-layout)
- [Quick start](#quick-start)
- [Validation and testing](#validation-and-testing)
- [Datasets and data governance](#datasets-and-data-governance)
- [Limitations and implementation status](#limitations-and-implementation-status)
- [Research directions](#research-directions)
- [Acknowledgements and references](#acknowledgements-and-references)

---

## Objectives

The project is designed to:

1. **Inventory heterogeneous inputs** and retain structured records of discovered imaging files.
2. **Route by modality** so that each imaging type receives an appropriate processing or validation workflow.
3. **Standardize image representations** where required, while retaining relevant source information.
4. **Handle medical-image formats** including DICOM and NIfTI.
5. **Reconstruct volumetric CT data** using geometric slice ordering and preserve relevant spatial information.
6. **Validate outputs technically** through image-readability, dimensional, pixel, metadata, and geometry checks.
7. **Record processing evidence** through manifests, QC summaries, experiment reports, and reproducibility metadata.
8. **Separate source data, generated outputs, and reports** to support traceability and safer data handling.

## Architecture

The intended workflow is modular: data are inventoried, relevant metadata are inspected, and records are directed to modality-specific branches. Each branch produces processing outputs and technical-QC evidence appropriate to its scope.

```mermaid
flowchart TD
    A["Authorized imaging inputs"] --> B["Inventory and file inspection"]
    B --> C["Metadata and modality identification"]
    C --> D{"Modality route"}

    D --> E["Brain CT processing"]
    D --> F["Chest CT DICOM workflow"]
    D --> G["Chest X-ray workflow"]
    D --> H["Brain MRI header validation"]

    E --> I["Technical quality checks"]
    F --> I
    G --> I
    H --> I

    I --> J["Processing manifests"]
    I --> K["QC summaries and experiment reports"]
    I --> L["Structured outputs and audit evidence"]
```

The diagram describes the project workflow at a conceptual level. The repository includes modality-specific implementations and notebooks; it should not be interpreted as evidence that every branch is already exposed through one unified, production-ready orchestration API.

## Modality coverage

| Modality | Input format represented | Implemented or recorded scope |
|---|---|---|
| Brain CT | JPEG and CT/mask research data | Grayscale handling, experimental intensity-based masking, and technical mask/image checks |
| Chest CT | DICOM | Series ordering, volume reconstruction, HU handling, windowing, resampling/cropping experiments, and geometry/QC checks |
| Chest X-ray | PNG and CR DICOM | Grayscale conversion, percentile-based intensity scaling, aspect-ratio-preserving resize, padding, DICOM pixel preservation, and preview QC |
| Brain MRI | NIfTI | Routing and header-level validation in the recovered run; voxel-level preprocessing was not performed |

## Recorded results

The recovered multimodal dashboard dated **16 November 2026** records **750 discovered records**: 748 in-scope imaging records and two auxiliary image files excluded from the medical-imaging workflow.

### Recovered multimodal dashboard

| Branch | Records | Recorded scope | Recorded status |
|---|---:|---|---|
| Brain CT | 67 | Preprocessing and technical QC | PASS |
| Chest CT | 150 | 3D reconstruction, HU handling, and multi-window QC | PASS |
| Chest X-ray | 39 | 38 PNG images and one CR DICOM image | PASS |
| Brain MRI | 492 | Routing and NIfTI header validation only | ROUTING_AND_HEADER_VALIDATED |
| Auxiliary files | 2 | Excluded | EXCLUDED |
| **Total discovered** | **750** | **748 in-scope imaging records** | |

The status labels above are taken from the recovered dashboard. They describe the scope and outcome recorded for that run; they are not measures of diagnostic accuracy or clinical performance.

### Additional experiments and audits

These results are documented separately from the recovered dashboard. They should not be merged into one claim of a single end-to-end production run.

<details>
<summary><strong>Brain CT — experimental intensity-based masking</strong></summary>

- 67 input JPEG images were marked `processed_experimental`.
- Input and output dimensions were 650 × 650.
- Reported mask coverage ranged from approximately 6.91% to 36.31%, with a mean of approximately 27.62%.
- The supplied method uses intensity thresholding, connected-component selection, morphological closing, and contour filling.

**Validation qualification:** the accompanying before/after report explicitly states that these masks are **not anatomically validated**. This experiment must not be described as validated skull stripping or clinically reliable brain segmentation.

A separate CT/mask alignment audit recorded 88 readable CT images: 84 had readable matching masks and four had no matching mask. Dimensions matched for the 84 available pairs. This is a pairing and dimensional-consistency check, not an assessment of segmentation-label correctness.

</details>

<details>
<summary><strong>Chest CT — single-series resampling and slice-export experiment</strong></summary>

The separate experiment used 150 source DICOM slices and reported:

| Parameter | Recorded value |
|---|---:|
| Original dimensions (XYZ) | 512 × 512 × 150 |
| Original spacing (XYZ) | 0.5429688 × 0.5429688 × 2.0 mm |
| Target spacing | 1.0 × 1.0 × 1.0 mm |
| Resampled array shape (ZYX) | 300 × 278 × 278 |
| Cropped array shape (ZYX) | 300 × 265 × 278 |
| Generated slice images | 300 |
| Output dimensions | 512 × 512 |
| Lung window | −600 HU centre, 1500 HU width |

The experiment includes a threshold-based body-envelope heuristic, cropping, lung-window clipping, normalization, and slice export.

**Validation qualification:** the body-envelope operation is heuristic and requires visual review. A separate 150-row input audit marks the individual source-to-output mapping as unconfirmed. The 300-row output report documents generated slices; it does not establish a verified one-to-one mapping from each of the 150 source files to an output file.

</details>

<details>
<summary><strong>Chest X-ray — 38-image PNG reproducibility run</strong></summary>

A separate run of the repository's portable PNG processor reported:

| Check | Result |
|---|---:|
| Input PNG images | 38 |
| Successfully processed | 38 |
| Failed | 0 |
| Output size | 512 × 512 |
| Output mode | 8-bit grayscale (`L`) |
| Saved-output reopen check | PASS |

Processing steps:

1. Convert the image to grayscale.
2. Calculate the per-image 1st and 99th intensity percentiles.
3. Clip and linearly scale intensity values to the 8-bit range.
4. Resize while preserving aspect ratio.
5. Centre the result on a 512 × 512 canvas with padding.
6. Save the PNG and record per-image processing metadata.
7. Reopen each saved output and verify its dimensions and grayscale mode.

The recovered CR DICOM QC is documented separately and records raw-pixel preservation and a DICOM VOI-window display preview.

</details>

<details>
<summary><strong>Brain MRI — header-validation scope</strong></summary>

The recovered dashboard records 492 NIfTI files with header-level validation only. The common recorded header properties were:

| Property | Recorded value |
|---|---|
| Shape | 182 × 218 × 182 |
| Voxel spacing | 1 × 1 × 1 mm |
| Orientation | RAS |
| Data type | `float32` |
| Header checks | 492/492 PASS |

Voxel-level MRI preprocessing was **not** performed in the recovered run.

</details>

## Implementation details

### Chest X-ray PNG processor

The portable processor is located at:

`src/mlhealth360/processors/chest_xray_png.py`

It provides a command-line interface for processing a directory of PNG, JPG/JPEG, BMP, TIF, or TIFF images. For each input, it records original and output dimensions, resized-content dimensions, percentile bounds, status, and any processing error.

### Brain CT experimental processor

`src/mlhealth360/processors/brain_ct_experimental_masking.py`

This file preserves the supplied intensity-threshold and connected-component masking experiment. It uses environment-specific input/output paths that must be configured before execution. Treat its masks as experimental outputs requiring anatomical review.

### Chest CT single-series experiment

`src/mlhealth360/processors/chest_ct_single_series_experiment.py`

This file preserves the supplied DICOM series workflow, including GDCM ordering, LPS reorientation, isotropic resampling, heuristic body-envelope masking, cropping, lung-window normalization, and 512 × 512 slice export. Its paths are Colab-oriented and must be configured for the target runtime.

### Research notebooks

- `notebooks/MLHealth360_Upgraded_Unified_Preprocessing.ipynb` — upgraded DICOM-first research workflow.
- `notebooks/Chest_Xray_Automated_Preprocessing_Colab.ipynb` — upload-driven Chest X-ray PNG preprocessing workflow.
- `notebooks/source_exports/` — source-script exports supplied with the project.

The upgraded DICOM-first notebook is an additional research workflow. It is not proof that every one of its branches produced the earlier recovered dashboard.

## Repository layout

```text
preprocessing_pipeline/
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
│   ├── supplied_preprocessing_pipeline_guide.docx
│   ├── week1_dataset_and_preprocessing_plan.docx
│   ├── PROJECT_SCOPE_AND_EVIDENCE.md
│   └── DATASET_AND_VISUAL_EVIDENCE_NOTICE.md
│
├── examples/
│   └── run_chest_xray_png.md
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
│       └── prototypes/
│
└── tests/
    └── test_chest_xray_png.py
```

The raw dataset archives are distributed separately and are not required to browse the source repository. The `data/raw/` directory in GitHub contains the dataset catalogue and manifest, not the full imaging archives.

## Quick start

### 1. Environment

Python **3.10 or later** is recommended. Create and activate a virtual environment before installing dependencies.

**Windows PowerShell**

```powershell
py -3 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

**Linux / macOS**

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

The requirements file specifies minimum versions. Exact package versions from the historical execution environment were not fully captured; therefore, this setup is not yet a fully pinned reproduction environment.

### 2. Prepare input data

Obtain the appropriate dataset through an authorized source and place the Chest X-ray PNG inputs in a local directory such as:

`data/chest_xray_png/`

Do not commit raw medical images or patient-related metadata to a public repository.

### 3. Run the Chest X-ray PNG processor

**Windows PowerShell**

```powershell
$env:PYTHONPATH = "src"

python -m mlhealth360.processors.chest_xray_png `
  --input .\data\chest_xray_png `
  --output .\outputs\chest_xray_png `
  --report .\outputs\chest_xray_png\per_image_results.csv `
  --summary .\outputs\chest_xray_png\summary.json `
  --package .\outputs\chest_xray_png_results.zip
```

**Linux / macOS**

```bash
PYTHONPATH=src python -m mlhealth360.processors.chest_xray_png \
  --input ./data/chest_xray_png \
  --output ./outputs/chest_xray_png \
  --report ./outputs/chest_xray_png/per_image_results.csv \
  --summary ./outputs/chest_xray_png/summary.json \
  --package ./outputs/chest_xray_png_results.zip
```

The command writes processed PNGs, a per-image CSV report, a JSON summary, and a ZIP of the generated outputs. The output path is deliberately kept under `outputs/` so that running the example does not overwrite the historical evidence reports committed under `reports/`.

### 4. Run the included tests

From the repository root:

```bash
python -m pytest -q tests/
```

The current automated tests cover the Chest X-ray PNG processor's 512 × 512 grayscale output and its handling of constant-intensity images. They do not constitute comprehensive validation of all modalities.

## Validation and testing

The recovered project evidence includes the following technical checks where applicable:

- Input readability and output reopen checks.
- Image dimensions and grayscale-mode checks.
- DICOM metadata and pixel-data inspection.
- Geometric DICOM slice ordering.
- Hounsfield Unit conversion comparisons.
- Reconstructed-volume geometry checks.
- NIfTI round-trip checks.
- CT/mask dimensional-consistency checks.
- Per-image and per-slice processing reports.
- Aggregate modality QC dashboards.

A passing technical check establishes only the property tested. For example, a matching image/mask shape does not prove that the mask is anatomically correct; a successful file conversion does not establish diagnostic suitability.

## Datasets and data governance

The project materials refer to several medical-imaging collections, including:

- Brain CT JPEG images.
- NLST Chest CT DICOM series.
- Stony Brook COVID-19 Chest X-ray DICOM.
- JUH Unpaired Brain MR-CT.
- MISTIE/CLEAR Head CT.
- Head CT PNG images with hemorrhage labels.
- Brain Normal/Stroke image collection.
- Chest X-ray PNG images.

Dataset filenames, archive sizes, file counts, checksums, and available licence notes are recorded in:

- `data/raw/DATASET_CATALOG.md`
- `data/raw/dataset_manifest.csv`

**The raw archives are distributed separately from this repository.** The presence of a dataset in a development workspace does not itself grant permission to redistribute it.

The supplied NLST and Stony Brook citation files state CC BY 4.0 terms and include attribution details. Several other uploaded dataset archives did not contain an explicit redistribution licence in the supplied materials. The MISTIE/CLEAR collection includes clinical-trial-derived imaging and demographics/diagnosis metadata; the JUH README describes IRB approval and consent but does not itself establish a public redistribution licence.

Before sharing any dataset or visual evidence publicly:

- Verify the original source terms and permitted use.
- Preserve required citations and attribution.
- Confirm that redistribution of example scan images is permitted.
- Remove patient-identifiable or confidential information.
- Keep restricted material in approved, access-controlled storage.

See `PUBLIC_GITHUB_WARNING.md` and `docs/DATASET_AND_VISUAL_EVIDENCE_NOTICE.md` before publishing.

## Limitations and implementation status

The repository is a research and engineering codebase, not a clinically validated product. The following distinctions are important:

| Area | Current status |
|---|---|
| Chest X-ray PNG processor | Portable Python module with CLI and two unit tests |
| Brain CT masking | Experimental intensity-based implementation; not anatomically validated |
| Chest CT processing | Single-series experimental script; heuristic masking requires review |
| Unified DICOM workflow | Research notebook; validate independently before production use |
| Brain MRI | Header-level validation in recovered run; no voxel preprocessing |
| Full orchestration package | Original standalone production contracts/orchestrator modules are not all present |
| Clinical validation | Not performed |
| Diagnostic model training | Not performed |
| Pinned, reproducible environment | Not yet established |

No diagnostic model was trained in the recorded project phase. No diagnostic inference, clinical validation, or claim of clinical safety is made.

## Research directions

Potential next engineering milestones include:

1. Complete and test a package-level orchestration layer with explicit processor contracts.
2. Add automated tests for Brain CT, Chest CT, DICOM handling, routing, and manifest integrity.
3. Evaluate Brain CT masks using appropriate reference annotations and anatomical metrics before making segmentation claims.
4. Strengthen Chest CT source-to-output traceability and independently review the body-envelope heuristic.
5. Recover and pin exact dependency versions from the validated runtime.
6. Add configuration-driven paths, logging, deterministic run identifiers, and versioned processing manifests.
7. Validate the upgraded DICOM workflow on authorized, independently reviewed datasets.

These are proposed development milestones, not functionality claimed as complete.

## Acknowledgements and references

Dataset-specific citations and licence notes should be retained with the corresponding source archives. The supplied materials include the following references:

- **NLST Chest CT:** National Lung Screening Trial Research Team. (2013). *Data from the National Lung Screening Trial (NLST)* [Data set]. The Cancer Imaging Archive. [https://doi.org/10.7937/TCIA.HMQ8-J677](https://doi.org/10.7937/TCIA.HMQ8-J677). The included `CITATION.txt` states CC BY 4.0.
- **Stony Brook COVID-19 Chest X-ray:** Saltz, J., et al. (2021). *Stony Brook University COVID-19 Positive Cases* [Data set]. The Cancer Imaging Archive. [https://doi.org/10.7937/TCIA.BBAG-2923](https://doi.org/10.7937/TCIA.BBAG-2923). The included `CITATION.txt` states CC BY 4.0.
- **JUH Unpaired Brain MR-CT:** Al-Kadi, O. S., et al. (2022). *Unpaired MR-CT brain dataset for unsupervised image translation*. Data in Brief, 42, 108109. [https://doi.org/10.1016/j.dib.2022.108109](https://doi.org/10.1016/j.dib.2022.108109).
- **MISTIE/CLEAR Head CT:** the supplied dataset README cites Muschelli, J., et al. (2015). *Validated automatic brain extraction of head CT images*. NeuroImage, 114, 379–385. [https://doi.org/10.1016/j.neuroimage.2015.03.074](https://doi.org/10.1016/j.neuroimage.2015.03.074).

## Project notebook

The current Kaggle notebook reference supplied for this project is:

[Open MLHealth360 on Kaggle](https://www.kaggle.com/code/raunakvarma31/preprocessin-pipeline-mlhealth360/edit)

Kaggle authentication and access to the underlying datasets may be required.

---

<div align="center">

**MLHealth360**

*Reliable preprocessing begins with traceable data, modality-aware workflows, and evidence-led validation.*

</div>
