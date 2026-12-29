# MLHealth360 — Recovery Instructions

## Project structure

The archive contains the MLHealth360 workspace, including:

- Routing inventory
- Dispatch report
- Brain CT processed outputs
- Chest CT reconstructed volume
- Chest CT window channels
- Chest X-ray PNG outputs
- Original CR DICOM and raw pixel array
- Modality processing manifests
- Quality-control reports
- Project configuration
- Architecture documentation

## Restoring after a Kaggle session restart

1. Save the notebook output using Kaggle's Save Version feature.
2. Add the saved notebook output as a data source in a new session.
3. Locate MLHealth360_recovery_bundle.zip under /kaggle/input.
4. Extract the ZIP archive into /kaggle/working.

Example:

```python
from pathlib import Path
import zipfile

ARCHIVE = Path("/kaggle/input/your-notebook-output/MLHealth360_recovery_bundle.zip")

with zipfile.ZipFile(ARCHIVE) as z:
    z.extractall("/kaggle/working")

BASE = Path("/kaggle/working/MLHealth360")
print("Workspace restored:", BASE.exists())
```

The original source datasets must also be attached to the new notebook
to reproduce processing operations.

## Integrity

The file artifact_inventory.csv contains SHA-256 checksums
for project files that were present when the inventory was generated.

The original source datasets under /kaggle/input are not copied
into this archive.

## Project scope

Full preprocessing and QC:
- Brain CT
- Chest CT
- Chest X-ray

Routing and header validation only:
- Brain MRI

This project is a preprocessing and routing system.
It is not a clinically validated diagnostic system.