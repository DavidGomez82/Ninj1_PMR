GP_Calculation.py - Generalized Polarization Analysis of Membrane Images

This repository contains the Python script GP_Calculation.py used for the analysis of Generalized Polarization (GP) from confocal microscopy images of membrane-labeled cells. The script processes paired image sequences from two fluorescence channels, isolates membrane regions using adaptive thresholding and edge detection, calculates GP values for each time point, and generates publication-ready plots showing GP dynamics over time.

Overview

The aim of this analysis is to quantify membrane fluidity and lipid order using the Generalized Polarization (GP) approach in cells labeled with environment-sensitive dyes (such as Prodan, Laurdan, or similar). The GP value is calculated from two spectral channels and provides information about membrane packing and lipid phase separation.

GP = (I_ch1 - I_ch2) / (I_ch1 + I_ch2)

The data originates from confocal microscope experiments (e.g., Leica TCS SP8, Zeiss LSM 880) where time-series images are acquired in two spectral channels to capture membrane dynamics over time.

To achieve this, we developed a Python-based analysis pipeline that:

Processes paired image sequences: Loads channel 1 and channel 2 images for each time point
Isolates membrane regions: Uses adaptive thresholding and edge detection to identify membrane structures
Removes internal cellular structures: Applies intensity-based filtering to eliminate intracellular regions
Calculates GP values: Computes GP for each membrane pixel using the formula above
Excludes extreme values: Filters out -1 and 1 GP values for robust statistics
Generates GP colormaps: Creates overlay images showing GP distribution on membranes
Analyzes GP over time: Produces time-series plots of mean GP values
Exports data: Saves results for downstream analysis
Data Export from Microscope Software

The confocal microscope software (e.g., Leica LAS X, Zeiss ZEN, Nikon NIS-Elements) typically exports time-series images as:

Individual TIFF files: Each time point and channel saved as separate image files
Single multi-page TIFF: All time points contained in one file per channel
Proprietary formats: .lif (Leica), .czi (Zeiss), .nd2 (Nikon)
This script is designed for individual TIFF files. If your data is in a proprietary format, export it as a sequence of TIFF files or use ImageJ/Fiji to convert to TIFF stack and then split into individual images.

Important: Ensure your images are named with consistent patterns (e.g., ch1_time001.tif, ch2_time001.tif) so the script can pair them correctly.

Script Summary

GP_Calculation.py is the main analysis script that:

Loads paired channel images: Reads channel 1 and channel 2 images for each time point
Preprocesses images: Applies Gaussian blur to reduce noise
Isolates membrane regions: Uses intensity percentile thresholding to identify membrane structures
Removes intracellular regions: Eliminates bright internal structures using area_closing and morphological operations
Detects membrane edges: Applies Sobel and Canny edge detection to define membrane boundaries
Dilates edges: Expands membrane regions for better statistics
Calculates GP per pixel: Computes GP for each membrane pixel
Filters extreme values: Excludes GP values of -1 and 1 for robust statistics
Generates GP maps: Creates overlay images showing GP distribution
Analyzes time series: Produces GP dynamics plots over time
Critical Parameters

For GP Analysis Parameters

intensity_percentile (Line in process_image function)

Default value: 68
Description: Percentile threshold for identifying bright intracellular regions to remove. This parameter is critical for membrane isolation.
Impact:

Higher values (75-90): More aggressive removal, keeps only the brightest membrane regions
Lower values (50-68): More conservative, may retain some intracellular structures
Recommendation: Start with 75-80 for membrane-specific analysis. Higher values ensure only membrane structures remain.
Adjustment: Increase to 75-90 to focus exclusively on membrane regions
min_size (Line in process_image function)

Default value: 1500
Description: Minimum object size (in pixels) to keep during morphological cleaning
Impact: Removes small artifacts and noise below this threshold
Adjustment: Increase if small structures remain, decrease if membrane regions are being removed
Dilation Kernel Size (Line in process_image function)

Default value: (3, 3)
Description: Kernel size for dilating membrane edges
Impact: Larger kernels capture more membrane pixels for better statistics
Adjustment: Increase to (5, 5) or (7, 7) for thicker membrane regions
For Time-Series Analysis

ch1_images (Line ~Line 200)

Description: List of channel 1 image paths for each time point
Impact: Must be in chronological order
Adjustment: Update with your specific file paths
ch2_images (Line ~Line 201)

Description: List of channel 2 image paths for each time point
Impact: Must match the order of channel 1 images
Adjustment: Update with your specific file paths
File Naming Convention

Critical for proper pairing of channels: Files must be named consistently across channels and time points.

Good naming examples:

Channel 1 files:

ch10000.tif, ch10001.tif, ..., ch10008.tif
ch1_t001.tif, ch1_t002.tif, ..., ch1_t010.tif
red_001.tif, red_002.tif, ..., red_010.tif
Channel 2 files:

ch20000.tif, ch20001.tif, ..., ch20008.tif
ch2_t001.tif, ch2_t002.tif, ..., ch2_t010.tif
blue_001.tif, blue_002.tif, ..., blue_010.tif
Bad naming examples:

ch10000.tif, ch10008.tif, ch10001.tif (non-sequential)
ch1_t1.tif, ch1_t10.tif, ch1_t2.tif (alphabetical sorting fails)
Missing time points or mismatched channel pairs
Note: The script uses zero-padded numbering (e.g., 0000, 0001) which ensures correct sorting.

How to Use GP_Calculation.py

Step 1: Prepare Your Data

Ensure your time-series images are saved as individual TIFF files
Verify that channel 1 and channel 2 images are paired correctly for each time point
Organize files with consistent naming patterns
Place all image files in a single folder (one experiment per folder)
Step 2: Set Up the Script

bash
# Copy the script to your experiment folder
cp /path/to/GP_Calculation.py /path/to/your/experiment/folder/

# Navigate to the folder containing your images
cd /path/to/your/experiment/folder/
Step 3: Edit the Script

Open GP_Calculation.py in a text editor and update the image paths:

python
# CONFIGURATION - UPDATE THESE PATHS
# For single image analysis:
processor1.load_image("/path/to/your/ch1_image.tif")
processor2.load_image("/path/to/your/ch2_image.tif")

# For time-series analysis:
path = "/path/to/your/experiment/folder/"
ch1_images = [path+"ch10000.tif", path+"ch10001.tif", ...]
ch2_images = [path+"ch20000.tif", path+"ch20001.tif", ...]
Step 4: Adjust Critical Parameters

python
# In the process_image function:
def process_image(self, intensity_percentile=80, min_size=1500):
    # Increase intensity_percentile to 80-90 for membrane-specific analysis
    # This ensures only membrane regions are kept
Step 5: Run the Analysis

bash
# Run the script
python GP_Calculation.py
Step 6: Review Results

Console output: Shows GP calculation progress and statistics
GP histogram: Displays distribution of GP values with mean marked
GP colormap: Shows GP distribution overlaid on original image
Time-series plot: Displays GP dynamics over all time points
Output files: Exported PDF images and data files
Output Files

1. GP Distribution Histogram

Description: Histogram showing the distribution of GP values from membrane pixels

Features:

Blue bars: Distribution of GP values
Red dashed line: Mean GP value
X-axis: GP value (range: -1 to 1)
Y-axis: Pixel count
Use: Quality control and understanding GP distribution

2. GP Colormap Overlay

Description: Visual representation of GP values overlaid on original image

Features:

Background: Original membrane image (magma colormap)
Overlay: GP values on membrane regions (BrBG colormap)
Colorbar: GP value legend
Use: Visual inspection of GP spatial distribution

3. GP Time-Series Plot

Description: Line plot showing mean GP values over time

Features:

Blue line: GP trajectory over time
Points: Individual GP measurements at each time point
X-axis: Time point number
Y-axis: Mean GP value
Use: Publication-ready figure for GP dynamics

4. GP_Analysis_Results.pdf

Description: Publication-ready PDF containing GP colormap overlay

Use: Directly for publication figures

Console Output Example

text
✓ Loaded: ch10000
✓ Loaded: ch20000

Processing image...
Generalized Polarization (GP) Results:
Number of edge pixels: 15234
Valid pixels (non-zero denominator): 14289
Pixels after removing extremes: 13952
Mean GP: 0.234
Std GP: 0.156
GP range: -0.342 to 0.678

Time 1: GP = 0.234
Time 2: GP = 0.241
Time 3: GP = 0.228
...
Time 9: GP = 0.215
Important Notes for GP Analysis

Critical: intensity_percentile Parameter

The intensity_percentile parameter in the process_image function is the most critical parameter for accurate membrane analysis:

Low values (50-65): Less aggressive removal, may include intracellular structures in GP analysis
Medium values (68-75): Balanced approach, removes most intracellular structures
High values (75-90): Aggressive removal, keeps only bright membrane regions
Recommended for membranes: Start with 75-80 and adjust based on results
Why it matters: Intracellular structures have different GP values than membranes and will skew your statistics if not removed properly.

Two-Channel Requirement

This script requires two channels for GP calculation:

Channel 1: First spectral channel (e.g., red channel, often higher wavelength)
Channel 2: Second spectral channel (e.g., blue channel, often lower wavelength)
Ensure both channels are properly aligned and acquired simultaneously.

Processing Multiple Time Points

The script automatically processes all time points in sequence:

Loads and processes both channels for each time point
Calculates GP values independently for each time point
Generates time-series plot showing GP dynamics
Exports results for further analysis
Requirements

This code was developed and tested using:

Python 3.11.8 or higher
NumPy (v1.24.0+) - For array operations and statistics
scikit-image (v0.21.0+) - For image processing (morphology, filters, feature detection)
OpenCV (cv2) (v4.8.0+) - For image processing (Gaussian blur, dilation, addWeighted)
Matplotlib (v3.7.0+) - For generating plots and colormaps
tifffile (v2023.0.0+) - For reading TIFF files
Pandas (v2.0.0+) - For data export (optional)
pathlib - For path operations
os - For file operations



Notes for Interactive Environments

If using Spyder, Jupyter Notebook, or other IPython environments, ensure that inline plotting is enabled by including the following line at the beginning of each script or cell:

# %matplotlib inline
This ensures all visualizations are displayed directly within the notebook or console output pane.
