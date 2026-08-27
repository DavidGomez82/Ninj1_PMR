ActinIntensity.py - SiR-Actin Z-Stack Intensity Analysis

This repository contains the Python script ActinIntensity.py used for the analysis of SiR-actin fluorescence intensity across z-stack images acquired from confocal microscopy. The script processes individual z-stack image sequences, calculates mean fluorescence intensity per z-slice, and generates publication-ready plots showing intensity distribution along the z-axis.

Overview

The aim of this analysis is to characterize the distribution and intensity profile of SiR-actin labeled structures (such as filopodia, stress fibers, or cortical actin) across the z-axis of cells imaged by confocal microscopy. The data originates from confocal microscope experiments (e.g., Leica TCS SP8, Zeiss LSM 880) where a z-stack is acquired through the entire cell volume to capture actin organization in three dimensions.

To achieve this, we developed a Python-based analysis pipeline that:

Automatically processes z-stack image sequences: Reads all TIFF files in the specified folder and sorts them by z-position
Calculates mean intensity per slice: Computes the average fluorescence intensity for each z-plane
Identifies peak intensity: Locates the z-slice with maximum signal intensity
Generates intensity profiles: Creates plots showing intensity distribution across the z-axis
Exports data for downstream analysis: Saves results as CSV files for further processing in Excel, Prism, or other software
Data Export from Microscope Software

The confocal microscope software (e.g., Leica LAS X, Zeiss ZEN, Nikon NIS-Elements) typically exports z-stacks as either:

Individual TIFF files: Each z-slice saved as a separate image file (e.g., image_0001.tif, image_0002.tif, ...)
Single multi-page TIFF: All z-slices contained in one file
Proprietary formats: .lif (Leica), .czi (Zeiss), .nd2 (Nikon)
This script is designed for individual TIFF files. If your data is in a proprietary format, export it as a sequence of TIFF files or use ImageJ/Fiji to convert to TIFF stack and then split into individual images.

Important: Ensure your images are named with sequential numbering (e.g., slice_001.tif, slice_002.tif, etc.) so the script sorts them correctly by z-position.

Script Summary

ActinIntensity.py is the main analysis script that:

Loads all TIFF files: Reads every image file in the specified folder matching the file pattern (default: *.tif)
Sorts images by z-position: Uses natsort to ensure correct order (e.g., image_1.tif, image_2.tif, ... image_10.tif)
Calculates mean intensity for each slice: Computes the average pixel intensity of the entire image (or specific ROI if defined)
Identifies peak intensity: Determines the z-slice with the maximum fluorescence signal
Generates intensity profile plot: Creates a line plot showing mean intensity vs. z-slice position
Exports results: Saves mean intensities and filenames to CSV format
Critical Parameters

image_folder (Line ~70)

Default value: "/Users/davidgomez/Desktop/SirActin/Ezrin/04072026/464WT/1"
Description: Path to the folder containing your z-stack image files
Impact: This must be changed to your specific data folder path
Adjustment: Replace with the absolute or relative path to your experiment folder
file_pattern (Line ~74)

Default value: "*.tif"
Description: File pattern to match for image files
Impact: Determines which files are loaded
Adjustment: Change to "*.png", "*.jpg", or "*.tiff" depending on your file format
pre_images (Not in current script, but can be added)

Description: Number of pre-bleach/background images (if applicable)
Impact: Could be used for normalization if added
File Naming Convention

Critical for proper z-order sorting: Files must be named with sequential numbering that sorts correctly.

Good naming examples:

image_001.tif, image_002.tif, ..., image_041.tif
slice_01.tif, slice_02.tif, ..., slice_41.tif
z0001.tif, z0002.tif, ..., z0041.tif
Bad naming examples (will sort incorrectly):

image_1.tif, image_10.tif, image_11.tif, ..., image_2.tif (alphabetical sorting fails)
slice_a.tif, slice_b.tif, slice_c.tif (non-numeric)
The script uses natsort which handles natural sorting (e.g., image_1.tif → image_2.tif → ... → image_10.tif), but it's best practice to use zero-padded numbering.

How to Use ActinIntensity.py

Step 1: Prepare Your Data

Ensure your z-stack images are saved as individual TIFF files
Verify that files are named with sequential numbering (e.g., image_001.tif, image_002.tif, ...)
Place all image files in a single folder (one experiment per folder)
If using ImageJ/Fiji, export your stack as "Image Sequence" to generate individual files
Step 2: Set Up the Script

bash
# Copy the script to your experiment folder
cp /path/to/ActinIntensity.py /path/to/your/experiment/folder/

# Navigate to the folder containing your images
cd /path/to/your/experiment/folder/
Step 3: Edit the Script

Open ActinIntensity.py in a text editor and update the image_folder variable:

python
# Configuration - UPDATE THIS PATH
image_folder = "/path/to/your/experiment/folder"  # CHANGE THIS
If your images have a different extension, update file_pattern:

python
file_pattern = "*.png"  # Change if using PNG files
# or
file_pattern = "*.tiff"  # Change for .tiff extension
Step 4: Run the Analysis

bash
# Run the script
python ActinIntensity.py
Step 5: Review Results

Console output: Shows progress, each slice processed with intensity value
Intensity plot: Displays mean intensity vs. z-slice position with maximum marked in red
CSV file: intensity_results.csv containing z-slice, filename, and mean intensity
Output Files

1. intensity_vs_z.png

Description: Plot showing mean fluorescence intensity across z-slices
Features:

Blue line: intensity profile across z-axis
Red dot: slice with maximum intensity (labeled with z-position)
Grid lines for easy reading
X-axis: Z-slice position (0 = first slice)
Y-axis: Mean fluorescence intensity (arbitrary units)
Use: Directly for publication figures or as quality control
2. intensity_results.csv

Description: Raw data table containing all measurements
Columns:

z_slice: Slice number (0-indexed)
filename: Original image filename
mean_intensity: Calculated mean pixel intensity
Use: Import into Excel, Prism, or R for further statistical analysis
3. Console Output

text
Found 41 image files
Slice 0: image_001.tif - Mean intensity: 125.34
Slice 1: image_002.tif - Mean intensity: 132.78
...
=== SUMMARY ===
Total slices analyzed: 41
Average intensity: 145.23
Maximum intensity at slice 23: 187.45
Minimum intensity at slice 0: 98.12
Results saved to intensity_results.csv


Requirements

This code was developed and tested using:

Python 3.11.8 or higher
NumPy (v1.24.0+) - For array operations and statistics
tifffile (v2023.0.0+) - For reading TIFF files
Matplotlib (v3.7.0+) - For generating plots
Pandas (v2.0.0+) - For CSV export (optional)
natsort (v8.4.0+) - For natural sorting of filenames
glob (built-in) - For file pattern matching
os (built-in) - For path operations


Notes for Interactive Environments

If using Spyder, Jupyter Notebook, or other IPython environments, ensure that inline plotting is enabled by including the following line at the beginning of each script or cell:

# %matplotlib inline
This ensures all visualizations are displayed directly within the notebook or console output pane.

