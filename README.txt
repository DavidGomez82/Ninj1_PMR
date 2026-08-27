Membrane Intensity Coefficient of Variation (CV) Analysis - CVCalculator.py

This repository contains the Python scripts (CVCalculator.py) and data processing tools (CVCalculatorTotal.py) used in the analysis of membrane intensity heterogeneity. The analysis quantifies the coefficient of variation (CV) of fluorescent signal intensity along the cell membrane contour, providing insights into membrane organization and protein distribution patterns.

Overview

The aim of this analysis is to characterize the spatial heterogeneity of membrane-associated fluorescent signals under various experimental conditions. The data originates from high-resolution fluorescence microscopy, and the quantitative analysis focuses on the statistical distribution of intensities along the cell membrane contour.

To achieve this, we developed a Python-based analysis pipeline that:

Automatically detects and extracts the cell membrane contour from fluorescence images.
Quantifies intensity distribution along the membrane using Coefficient of Variation (CV).
Enables interactive selection of membrane segments for targeted analysis.
Visualizes intensity profiles and provides statistical metrics.
Supports dual-channel analysis for Generalized Polarization (GP) calculations.
Script Summary

The analysis is structured as a comprehensive Python class with the following main components:

1. MembraneAnalyzer Class

The core class that handles all membrane analysis operations:

load_image(): Loads and normalizes fluorescence images
process_image(): Processes images through the complete pipeline including blurring, thresholding, edge detection, and dilation
_extract_contour(): Extracts the membrane contour from processed edge masks
calculate_membrane_intensity(): Samples intensity values along the membrane contour
calculate_cv_segment(): Calculates CV for a specific membrane segment
calculate_cv_entire_membrane(): Calculates CV for the entire membrane
interactive_select_segment(): Enables interactive selection of membrane segments
_visualize_segment(): Visualizes the selected segment with detailed statistics
analyze_membrane_cv(): Complete analysis pipeline function
Features

Automated membrane detection: Uses intensity thresholding and edge detection to isolate the cell membrane
Contour extraction: Extracts continuous membrane contour from edge masks
CV calculation: Computes coefficient of variation (standard deviation/mean) for membrane intensity
Interactive segment selection: Click-based selection of start and end points for targeted analysis
Comprehensive visualization: Shows intensity profiles, histograms, and statistical summaries
Dual-channel support: Compatible with two-channel images for GP (Generalized Polarization) analysis
Adjustable contour thickness: Control membrane edge thickness through dilation parameters
Flexible intensity thresholding: The intensity_percentile parameter is the only value that needs to be modified when changing images
Critical Parameter: intensity_percentile

The intensity_percentile parameter is the most important parameter for successful membrane detection. This parameter controls the threshold for identifying the intracellular region:

Default value: 68 (optimized for most images)
Range: 50-95 (adjust based on image quality and signal-to-noise ratio)
Impact: Higher values (e.g., 80-95) are used for images with high background or weak membrane signal; lower values (e.g., 50-65) are used for images with strong membrane signal and low background
How to optimize intensity_percentile:

Start with the default value (68)
Check the visualization to ensure the membrane contour accurately follows the cell boundary
If the contour misses membrane regions (contour inside cell): Increase the value
If the contour extends beyond the membrane (contour outside cell): Decrease the value
Iterate until the contour precisely follows the membrane
The goal is to maximize the intensity_percentile value while keeping the calculation on the membrane:

python
# Example: Optimizing intensity_percentile
processor.process_image(intensity_percentile=68)  # Start here
processor.process_image(intensity_percentile=75)  # Increase if membrane is missed
processor.process_image(intensity_percentile=60)  # Decrease if background is included
Requirements

This codebase was developed and tested using:

Python 3.11.8
NumPy (v1.24.0+)
Matplotlib (v3.7.0+)
scikit-image (v0.22.0+)
OpenCV (v4.8.0+)
SciPy (v1.11.0+)
tifffile (v2023.0.0+)

Notes for Interactive Environments

If using Spyder, Jupyter Notebook, or other IPython environments, ensure that inline plotting is enabled by including the following line at the beginning of each script or cell:

# %matplotlib inline
This ensures all visualizations are displayed directly within the notebook or console output pane.

