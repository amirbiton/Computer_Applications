# Assignment 2: Image Generation and Hallucination Analysis

## Project Overview

This project investigates image manipulation and AI-generated hallucinations using images from the COCO 2017 Validation Dataset.

The project is implemented in Python using scientific computing and computer vision tools.

## Project Structure

- `Stage2_COCO_Working.ipynb`: Main Jupyter Notebook containing the implementation, experiments, and analysis.
- `reports/yolo_segmentation/`: Object segmentation results and quantitative analysis.
  - `annotated/`: Annotated images showing detected objects and segmentation masks.
  - `yolo_segmentation_results.csv`: Object detection and segmentation results.
  - `target_object_summary.csv`: Summary of target object area measurements.
  - `target_object_area_chart.png`: Visualization of target object area percentages.

## Object Segmentation

Object segmentation was performed using the YOLO11n-seg model.

The segmentation process was used to identify objects and estimate the percentage of the image occupied by the target object.

**Model:** YOLO11n-seg

**Confidence Threshold:** 0.25

## Technologies

- Python
- NumPy
- Pandas
- Matplotlib
- OpenCV
- Ultralytics YOLO
- Jupyter Notebook

## Project Status

The object segmentation stage has been completed, and the corresponding annotated images, CSV files, and visualization have been uploaded to this repository.

Further project components are documented in the Jupyter Notebook.

