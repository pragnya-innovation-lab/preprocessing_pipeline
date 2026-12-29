# Included datasets

All listed archives are stored under `data/raw/` once the dataset packs are extracted into this project folder.

| Dataset | Archive(s) | Contents | Licence / sharing note |
|---|---|---|---|
| Brain CT JPEG | `brain_ct_jpeg_67.zip` | 67 JPEG slices. | No licence statement found in supplied ZIP; verify source terms before public redistribution. |
| Chest X-ray PNG | `chest_xray_png_38_part01-of-02.zip`, `chest_xray_png_38_part02-of-02.zip` | 38 PNG images split into two smaller archives. | No licence statement found in supplied ZIP; verify source terms. |
| NLST Chest CT | `chest_ct_nlst_dicom_150_slices.zip` | 150 DICOM slices and `CITATION.txt`. | Included citation states CC BY 4.0. Attribute National Lung Screening Trial Research Team (2013), TCIA DOI https://doi.org/10.7937/TCIA.HMQ8-J677; redistributed by Saga IT. |
| Stony Brook COVID-19 Chest X-ray | `chest_xray_stony_brook_covid19_cr.zip` | One CR DICOM and `CITATION.txt`. | Included citation states CC BY 4.0. Attribute Saltz et al. (2021), TCIA DOI https://doi.org/10.7937/TCIA.BBAG-2923; redistributed by Saga IT. |
| MISTIE/CLEAR Head CT | `mistie_clear_head_ct_part01-of-06.zip` through `part06-of-06.zip` | 35-subject non-contrast Head CT data release, subject `.tar.xz` files, README, demographics and manifest. | No explicit redistribution licence identified in the supplied README. Treat as restricted until original data-release terms are checked. The bundled `ichseg_0.16.1.tar.gz` software package was omitted; it is not scan data. |
| JUH Unpaired Brain MR-CT | `juh_unpaired_brain_mr_ct_179_slices.zip` | 179 2D axial MR/CT slices from 20 patient volumes with corresponding dataset structure/readme. | README documents IRB approval and consent, but no public redistribution licence. Verify publisher terms. Cite Al-Kadi et al., Data in Brief 42 (2022), 108109, DOI https://doi.org/10.1016/j.dib.2022.108109. |
| Head CT PNG with hemorrhage labels | `head_ct_png_200_hemorrhage_labels.zip` | 200 PNG images and `labels.csv`. | No licence statement found in supplied ZIP; verify provenance, label provenance and redistribution terms. |
| Brain Normal/Stroke images | `brain_data_organised_normal_stroke_2500_images.zip` | 2,500 JPG images: 1,550 Normal and 950 Stroke. | No licence/attribution document found in supplied ZIP; verify provenance and redistribution terms. |

## Public GitHub warning

This directory contains raw medical-imaging archives. Uploading these to a public GitHub repository is not recommended unless the rights to redistribute each dataset and your organisation's governance rules have been confirmed. The two archives with supplied CC BY 4.0 citation files have attribution requirements. Several other datasets do not include a redistribution licence in the supplied materials.

The MISTIE/CLEAR data are derived from clinical trials and include a demographics/diagnosis table. Keep the full data bundle in private, access-controlled storage unless its terms specifically authorize your use and redistribution.

## Recommended workflow

- Public repository: source code, documentation, aggregate QC reports, and dataset acquisition instructions.
- Private storage: raw scan archives and generated pixel-level images.
- Do not put patient images, DICOM/NIfTI, credentials or private data into a public branch merely because Git ignores them.
