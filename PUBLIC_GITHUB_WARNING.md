# Do not upload the full dataset folder to a public GitHub repository without review

This package includes raw medical-image archives. Some have explicit CC BY 4.0 notices; several others do not include a redistribution licence in the supplied files. The MISTIE/CLEAR archive includes clinical-trial-derived imaging and demographic/diagnosis metadata. The JUH archive documents IRB approval and consent but not a public redistribution licence in the supplied readme.

**Recommended approach:**
1. Keep the full dataset package in private, access-controlled storage.
2. Put only code, documentation, de-identified aggregate results and dataset download instructions in the public GitHub repository.
3. If approved datasets must be stored with the project, use controlled storage or Git LFS only after confirming permissions.

GitHub's ordinary web uploader has per-file size limits, and Git repositories reject ordinary files over 100 MB. The MISTIE/CLEAR archive in this folder is approximately 410 MB, so it cannot be committed as a normal Git file. The Chest X-ray PNG archive is also too large for the standard browser upload limit.
