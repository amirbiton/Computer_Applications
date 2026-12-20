# Assignment 2: Image Generation and Hallucination Analysis

## Project Overview

This project investigates image manipulation and AI-generated hallucinations using images from the COCO 2017 Validation Dataset.

The project involves generating and integrating artificial objects into original images, followed by object segmentation and quantitative analysis.

The implementation is based on Python and scientific computing and computer vision tools.

## Project Structure

- `Stage2_COCO_Working.ipynb`: Main Jupyter Notebook containing the implementation, experiments, and analysis.
- `images/originals/`: Original images selected from the COCO 2017 Validation Dataset.
- `images/final/`: Modified images containing artificially generated objects.
- `records_final.zip`: Archive containing the available object and final composition JSON records.
- `reports/yolo_segmentation/`: Object segmentation results and quantitative analysis.
  - `annotated/`: Annotated images showing detected objects and segmentation masks.
  - `yolo_segmentation_results.csv`: Object detection and segmentation results.
  - `target_object_summary.csv`: Summary of target object area measurements.
  - `target_object_area_chart.png`: Visualization of target object area percentages.
- `scripts/`: Supporting Python scripts used in the project.

## Image Generation and Composition

Artificial objects were generated using AI-based image generation tools and integrated into selected COCO images.

Image composition included object resizing, visual adjustments, and placement within the original images.

## Object Segmentation and Quantitative Analysis

Object segmentation was performed using the YOLO11n-seg model.

The segmentation process was used to identify objects and estimate the percentage of the full image occupied by the target object.

**Model:** YOLO11n-seg

**Confidence Threshold:** 0.25

The estimated object area was calculated as the number of pixels in the target object's segmentation mask divided by the total number of image pixels.

## Technologies

- Python
- NumPy
- Pandas
- Matplotlib
- OpenCV
- Ultralytics YOLO
- Jupyter Notebook

## Project Status

The project implementation, image composition, and object segmentation analysis have been documented in the Jupyter Notebook.

The repository includes the original images, modified images, available JSON records, segmentation outputs, quantitative results, and supporting scripts.
