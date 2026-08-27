README: Bleb Size and Cell Viability Analysis Pipeline

Overview

This repository contains two Python scripts for analyzing time-lapse microscopy data from osmotic shock experiments. The pipeline processes data from Incucyte experiments to quantify:

Bleb size (membrane bleb radius) over time
Cell viability via DRAQ7 intensity measurements
Both scripts handle multiple experimental conditions, replicates, and generate publication-ready plots.

File Structure

text
├── BlebSize_Analysis.py          # Calculates and plots bleb size
├── Draq7_Analysis.py             # Calculates and plots DRAQ7 intensity
└── data/
    └── OsmoticShocks_WT_Times.xlsx  # Input data file
Script 1: Bleb Size Analysis (BlebSize_Analysis.py)

Purpose

Calculates the radius of membrane blebs from cell area measurements and visualizes the data across different osmotic shock conditions.

Input Data

Hardcoded arrays representing bleb area measurements (in pixels), organized by:

Genotype: Wild Type (WT) vs. Ninj1 Knockout (Ninj1KO)
Condition: Osmotic shock (82 mOsm) at various timepoints (0h, 1h, 3h, 5h)
Replicates: 3 biological replicates (Rep1, Rep2, Rep3)
Processing Steps

Data Loading

Raw area measurements are loaded as numpy arrays
Data represents the perimeter of blebs (in pixels)
Radius Calculation

Bleb radius is calculated using: radius = perimeter / (2π)
This converts perimeter measurements to radius in microns
Statistical Aggregation

For each condition/timepoint, data from 3 replicates are:

Averaged (mean)
Standard deviation calculated
Creates a list of (mean, std) tuples for plotting
Visualization

Produces two plots:

Absolute time: x-axis shows actual hours (0-8h)
Relative time: x-axis shifted to align shock onset
Error bars represent standard deviation
Different colors/markers distinguish conditions
Outputs

BlebSizeTimesHypoShock.pdf: Plot showing bleb radius vs. absolute time
BlebSizeTimesHypoShockRelative.pdf: Plot showing bleb radius vs. relative time
Key Parameters

Time points: 8, 7, 6, 5, 4, 3, 2, 1 (hours)
Osmotic shock: 82 mOsm (hypotonic)
y-axis range: 3-13 μm
Script 2: DRAQ7 Intensity Analysis (Draq7_Analysis.py)

Purpose

Quantifies cell death/viability by measuring DRAQ7 fluorescence intensity (a cell-impermeant DNA dye that enters dead/dying cells).

Input Data

Excel file (OsmoticShocks_WT_Times.xlsx) containing DRAQ7 intensity measurements organized by:

Replicates: Rep1, Rep2, Rep3 (in separate sheet rows)
Conditions: Control, No Shock, Hypo Shock (82 mOsm) at 0h, 1h, 3h, 5h
Controls: Corresponding hypertonic controls for each timepoint
Processing Steps

Excel Reading

Uses xlrd library to read the Excel file
Extracts data from specific cell ranges for each condition
Data Extraction

For each condition, 3 replicate measurements are read:

Example: sheet1_025Hypo_0H_1Rep1, _2Rep1, _3Rep1
Time data extracted from column 1 (rows 8-20)
Normalization

Values multiplied by 100 to convert to percentage
Statistical Aggregation

Across 3 replicates:

Mean calculated
Standard deviation calculated
Visualization

Plot showing % DRAQ7-positive cells over time
Error bars show standard deviation
Vertical dotted lines indicate key timepoints (0, 1, 3, 5h)
Each condition shown with unique color/marker combination
Outputs

WTDraq7_Times.pdf: Plot showing DRAQ7 % over time
Key Parameters

Time points: Extracted from Excel (typically 0-8h)
y-axis range: -5 to 100%
Shock conditions: 82 mOsm shock with controls
Dependencies

Required Python Packages

text
numpy
matplotlib
pylab
xlrd
seaborn
Installation

bash
pip install numpy matplotlib xlrd seaborn
Usage Instructions

Running the Scripts

bash
# For bleb size analysis
python BlebSize_Analysis.py

# For DRAQ7 analysis
python Draq7_Analysis.py
Data Preparation

Ensure OsmoticShocks_WT_Times.xlsx is in the same directory as the script
For the DRAQ7 script, the Excel file structure should match the column indices used in the code
For the bleb script, raw area data is hardcoded - modify arrays if using different data
Customization

Colors/markers: Modify colors, markers, and line_styles lists
Time points: Adjust the time array
Figure size: Change figsize parameters
Output format: Modify savefig extension (PDF, PNG, EPS)
Experimental Context

Osmotic Shock Protocol

Cells subjected to hypotonic shock (82 mOsm)
Measurements taken at: 0h, 1h, 3h, 5h post-shock
Both WT and Ninj1KO cells analyzed
Measured Parameters

Bleb Radius: Indicates cell membrane integrity and bleb formation
DRAQ7 Intensity: Indicates cell membrane permeability (cell death)
Controls

No shock: Cells in normal medium
Hypertonic control: Iso-osmotic medium with equivalent osmolality change
Time controls: Matched timepoints without treatment
Output Interpretation

Bleb Size Plots

Larger radius = more extensive blebbing
Decrease over time may indicate recovery or cell death
Compare WT vs. Ninj1KO for differences in blebbing dynamics
DRAQ7 Plots

Higher % = more cell death
Compare shock vs. control conditions
Time-dependent increase indicates progressive cell death
Troubleshooting

Common Issues

File not found error

Ensure OsmoticShocks_WT_Times.xlsx is in the correct directory
Check file path in Draq7_Analysis.py
xlrd import error

Install xlrd: pip install xlrd
For newer Excel formats, may need openpyxl
Plot not displaying

Ensure %matplotlib inline is set for Jupyter
For scripts, add plt.show() at the end
Data mismatch

Verify column indices match Excel structure
Check row ranges (8:21, 41:54, 98:112) correspond to correct replicates
Customization for New Experiments

Adding New Conditions

Add new data arrays following the naming convention
Update data_Shock_Times list
Update labels_Shock_Timesk with new labels
Add new colors/markers if needed
Modifying Time Points

python
time = [new_time1, new_time2, ...]  # Update time array
Changing Normalization

Bleb script: Modify division factor (currently /(2*np.pi))
DRAQ7 script: Change multiplier (currently *100)



Notes for Interactive Environments

If using Spyder, Jupyter Notebook, or other IPython environments, ensure that inline plotting is enabled by including the following line at the beginning of each script or cell:

# %matplotlib inline
This ensures all visualizations are displayed directly within the notebook or console output pane.

