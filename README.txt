FRAP Analysis Pipeline - FRAP_Analysis.py

This repository contains the Python script FRAP_Analysis.py used for the analysis of Fluorescence Recovery After Photobleaching (FRAP) data. The script processes multiple FRAP measurements exported from Leica LAS X software, normalizes the recovery curves, and provides quantitative parameters including half-recovery time (t½), mobile fraction, and time constant (τ).

Overview

The aim of this analysis is to characterize the diffusion dynamics and mobility of fluorescently labeled proteins using FRAP microscopy. The data originates from Leica TCS SP8 gSTED microscope experiments, where a defined region of interest (ROI) is photobleached and the fluorescence recovery is monitored over time.

To achieve this, we developed a Python-based analysis pipeline that:

Automatically processes multiple FRAP measurements: Reads all CSV files exported from Leica software in the current directory
Performs background correction and normalization: Corrects for background fluorescence and normalizes to pre-bleach intensity
Groups data by experimental condition: Automatically identifies and groups files based on naming conventions (e.g., Control_, Lat_, Jasp_, WT458_, KO458_*, etc.)
Calculates average recovery curves: Computes mean ± standard deviation for each condition
Fits exponential recovery curves: Determines kinetic parameters including half-recovery time (t½), mobile fraction, and time constant (τ)
Generates publication-ready plots: Visualizes individual curves, average recovery with standard deviation, and exponential fits
Data Export from Leica Software

The Leica LAS X software exports FRAP measurements as CSV files with the following structure:

text
Time, ROI1, ROI2, ROI3
0.00, 1000.5, 995.2, 48.3
0.50, 1001.2, 994.8, 48.5
1.00, 998.7, 993.1, 48.1
...
Where:

Time: Time points in seconds (or frames)
ROI1: FRAP ROI (bleached region) intensity
ROI2: Reference ROI (control region) intensity
ROI3: Background ROI intensity
Important: Export your data from Leica LAS X with these columns in this exact order. The ROI order should be:

Photobleached region (FRAP ROI)
Reference region (non-bleached control)
Background region
Script Summary

FRAP_Analysis.py is the main analysis script that:

Loads all CSV files: Reads every CSV file in the current directory
Identifies experimental conditions: Groups files based on naming patterns:

Control_*.csv → Control condition
Lat_*.csv → Latrunculin treatment
Jasp_*.csv → Jasp treatment
458WT_*.csv → WT458 condition
458WTHypo_*.csv → WT458 Hypo condition
458KO_*.csv → KO458 condition
458KOHypo_*.csv → KO458 Hypo condition
464WT_*.csv → WT464 condition
464WTHypo_*.csv → WT464 Hypo condition
Performs data normalization for each file:

Background correction: FRAP_corrected = ROI1 - ROI3
Reference correction: Reference_corrected = ROI2 - ROI3
Double normalization: Normalized = (FRAP_corrected / Reference_corrected)
Pre-bleach normalization: Normalized = Normalized / mean(Normalized[:pre_images])
Calculates condition averages: Aligns all curves to common time points and computes mean ± standard deviation
Fits exponential recovery curves:

Uses function: A * (1 - exp(-t/τ)) + y₀
Extracts: half-recovery time (t½ = τ × ln(2)), mobile fraction (A/(1-y₀)), time constant (τ)
Generates visualizations: Individual curves, average ± SD, exponential fits, and parameter comparisons
Saves results: Exports average curves and parameters to CSV files
Critical Parameters

pre_images (Line ~18)

Default value: 5
Description: Number of pre-bleach images used to calculate the pre-bleach mean intensity
Impact: Determines the baseline for normalization. Should be set to the number of frames acquired before photobleaching
Adjustment: Check your experimental setup - if you acquired 5 frames before bleaching, keep the default
File Naming Convention

Critical for automatic grouping: Files must follow the naming pattern Condition_*.csv
Examples: Control_1.csv, Control_2.csv, Lat_1.csv, Lat_2.csv
The script will process all files: It will include all files matching the patterns
How to Use FRAP_Analysis.py

Step 1: Prepare Your Data

Export FRAP measurements from Leica LAS X software as CSV files
Ensure the CSV files have the correct column order: Time, ROI1, ROI2, ROI3
Name your files according to the condition they represent:

Control_1.csv, Control_2.csv, Control_3.csv, etc.
Lat_1.csv, Lat_2.csv, Lat_3.csv, etc.
458WT_1.csv, 458WT_2.csv, etc.
Step 2: Run the Analysis

bash
# Navigate to the folder containing your CSV files
cd /path/to/your/FRAP_data

# Run the script
python FrapTotalCal.py
Step 3: Review Results

Console output: Shows which files were loaded and processed
Average plots: Displays average recovery curves ± SD with exponential fits
Summary statistics: Prints half-recovery time, mobile fraction, and time constant for each condition
CSV files: Saves average curves as Condition.csv files
Requirements

This code was developed and tested using:

Python 3.11.8 or higher
NumPy (v1.24.0+)
Matplotlib (v3.7.0+)
Pandas (v2.0.0+)
SciPy (v1.11.0+)
glob (built-in)

Notes for Interactive Environments

If using Spyder, Jupyter Notebook, or other IPython environments, ensure that inline plotting is enabled by including the following line at the beginning of each script or cell:

# %matplotlib inline
This ensures all visualizations are displayed directly within the notebook or console output pane.

