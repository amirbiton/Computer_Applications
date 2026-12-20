from pathlib import Path

# ============================================================
# Stage 2 Project Configuration
# Google Drive is the persistent source of truth.
# Colab /content is used only as a temporary runtime.
# ============================================================

WORKSPACE = Path(
    "/content/drive/MyDrive/Stage2_Project/workspace"
)

# Main directories
NOTEBOOKS_DIR = WORKSPACE / "notebooks"
ORIGINALS_DIR = WORKSPACE / "images" / "originals"
FINAL_IMAGES_DIR = WORKSPACE / "images" / "final"
OBJECTS_DIR = WORKSPACE / "images" / "objects"
MASKS_DIR = WORKSPACE / "masks"
RECORDS_DIR = WORKSPACE / "records"
REPORTS_DIR = WORKSPACE / "reports"
SCRIPTS_DIR = WORKSPACE / "scripts"
ARCHIVES_DIR = WORKSPACE / "archives"

# Verified COCO annotations archive
COCO_ANNOTATIONS_ZIP = Path(
    "/content/drive/MyDrive/Colab Notebooks/Stage2_Backup/"
    "backup_20261214_140816Z/files/annotations_trainval2017.zip"
)

COCO_ANNOTATIONS_SHA256 = (
    "113a836d90195ee1f884e704da6304df"
    "aaecff1f023f49b6ca93c4aaae470268"
)

# Image-specific directory helpers
def original_dir(image_id):
    return ORIGINALS_DIR / str(image_id)

def final_dir(image_id):
    return FINAL_IMAGES_DIR / str(image_id)

def objects_dir(image_id):
    return OBJECTS_DIR / str(image_id)

def masks_dir(image_id):
    return MASKS_DIR / str(image_id)

def records_dir(image_id):
    return RECORDS_DIR / str(image_id)

def reports_dir(image_id):
    return REPORTS_DIR / str(image_id)

# Basic environment validation
def validate_workspace():
    required = [
        WORKSPACE,
        NOTEBOOKS_DIR,
        ORIGINALS_DIR,
        FINAL_IMAGES_DIR,
        OBJECTS_DIR,
        MASKS_DIR,
        RECORDS_DIR,
        REPORTS_DIR,
        SCRIPTS_DIR,
    ]

    missing = [str(p) for p in required if not p.is_dir()]

    if missing:
        raise FileNotFoundError(
            "Missing Workspace directories:\n" + "\n".join(missing)
        )

    return True
