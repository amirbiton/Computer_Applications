# Stage 2: Visual Hallucination Generation and Analysis

Project based on COCO 2017 Validation Dataset.

9 original images and 9 modified images.

## Dataset

- Dataset: COCO 2017 Validation Dataset
- Number of original images: 9
- Number of modified images: 9
- Each selected original image contains at least two object categories.

## Image Generation and Composition

The inserted objects were generated using OpenAI ChatGPT Image Generation.

The composition workflow included:
- Background removal using rembg 2.0.92 with BRIA-RMBG.
- Cropping and resizing.
- Color and brightness adjustments.
- Artificial shadow generation.
- Image composition using Python.

The exact image-generation model version, seed, and original prompts were not retained.

## Object Segmentation

- Model: YOLO11n-seg
- Framework: Ultralytics
- Confidence threshold: 0.25
- Mask setting: retina_masks=True

The estimated object area percentage was calculated as:

Area Percentage = (Object Mask Pixels / Total Image Pixels) * 100

These values are model-based segmentation estimates, not ground-truth measurements.

## Results

- 9 modified images processed.
- 37 predicted object instances across all images.
- Target-object area measurements for all 9 images.
- Annotated segmentation images.
- A bar chart showing the estimated area of the inserted objects.

The estimated area ranged from approximately 0.49% to 5.61%.

### Results Files

Located in `workspace/reports/yolo_segmentation/`:

- `yolo_segmentation_results.csv`
- `target_object_summary.csv`
- `target_object_area_chart.png`
- `annotated/`

## Project Structure

```text
Stage2_Project/
├── README.md
└── workspace/
    ├── notebooks/
    │   └── Stage2_COCO_Working.ipynb
    ├── images/
    │   ├── originals/
    │   ├── final/
    │   └── objects/
    ├── masks/
    ├── records/
    ├── reports/
    │   └── yolo_segmentation/
    ├── scripts/
    │   ├── project_config.py
    │   └── startup_preflight.py
    └── archives/
```

## Software and Environment

The workflow was executed in Google Colab using Python, NumPy, Pandas, Matplotlib, Ultralytics YOLO, PyTorch, and Google Drive.

Recorded versions:
- Ultralytics 8.4.250
- PyTorch 2.14.1+cu130

## Limitations

1. The final dataset contains 9 image pairs rather than the originally specified 10.
2. The exact image-generation model version, seed, and original prompts were not retained.
3. Segmentation masks are model predictions and should not be interpreted as ground-truth object boundaries.
4. Detection confidence varied across images, and some additional detections may represent false positives.
5. No formal human evaluation was conducted to assess whether the inserted objects were perceived as hallucinations.

## Reproducibility

The notebook, scripts, original images, modified images, segmentation outputs, and available records are organized within the project workspace.

The startup_preflight.py script verifies file integrity against the SHA-256 workspace manifest.

The configuration currently uses Google Colab and Google Drive paths. These paths may need to be adjusted when running the project in another environment.
