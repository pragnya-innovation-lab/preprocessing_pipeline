# GitHub upload instructions

1. Extract this ZIP.
2. Open `pragya-innovation-lab/preprocessing_pipeline`.
3. Create or switch to branch `raunak-varma`.
4. Choose **Add file -> Upload files** and upload the contents of the extracted folder to the repository root.
5. Do not select raw datasets, DICOM/NIfTI files, raw processed slice folders, installers or credentials.
6. Commit with message `Add MLHealth360 modality preprocessing code and reports`.

`.gitignore` does not stop a person from manually selecting a file in GitHub's web uploader. Only upload the files included in this package.


## Dataset files

The full bundle includes raw dataset archives under `data/raw/`, but those
archives are intentionally ignored by `.gitignore`. Do not upload them through
the GitHub browser uploader. Several do not have a redistribution licence in
the supplied material, and the largest archive exceeds GitHub's ordinary
single-file size limit. Keep them in private approved storage, or use an
approved data-hosting/Git LFS workflow after checking permissions.
