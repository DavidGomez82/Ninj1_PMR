#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Tue Dec 30 21:12:44 2025

@author: davidgomez
"""

import numpy as np
import matplotlib.pyplot as plt
from skimage import io, morphology, filters, feature
import cv2
import os
from pathlib import Path
import tifffile as tiff
from skimage.segmentation import watershed
from skimage.feature import peak_local_max
from skimage.morphology import area_closing
from scipy import ndimage
from scipy.interpolate import interp1d
from matplotlib.patches import Circle, Rectangle
import matplotlib.patches as patches

%matplotlib inline





class MembraneAnalyzer:
    def __init__(self):
        self.original_image = None
        self.processed_results = {}
        self.contour_points = None
        self.membrane_intensities = None
        self.cv_result = None
        
        
    def show_step(self, image, title, cmap='gray', pause=True):
        plt.figure(figsize=(5, 5))
        plt.imshow(image, cmap=cmap)
        plt.title(title)
        plt.axis('off')
        plt.show()
        
        if pause:
            input("Press Enter to continue...")
        
    def load_image(self, image_path):
        """Load a single image from file path"""
        try:
            if image_path.lower().endswith(('.tif', '.tiff')):
                import tifffile
                img = tifffile.imread(image_path)
            else:
                img = io.imread(image_path)
            
            # Convert to float and normalize
            if img.dtype != np.float32:
                img = img.astype(np.float32)
                img = (img - img.min()) / (img.max() - img.min() + 1e-8)
            
            self.original_image = img
            self.image_name = Path(image_path).stem
            print(f"✓ Loaded: {self.image_name}")
            return True
            
        except Exception as e:
            print(f"✗ Error loading {image_path}: {e}")
            return False
    
    def process_image(self, intensity_percentile=81, min_size=1500):
        """Process the loaded image using the provided pipeline"""
        if self.original_image is None:
            print("No image loaded!")
            return None
        
        img = self.original_image
        results = {'original': img.copy()}
        
        # Step 1: Gaussian blur
        results['blurred'] = cv2.GaussianBlur(img, (9, 9), 7)
        #self.show_step(results['blurred'], "Gaussian Blur")
        
        # Step 2: Intensity thresholding
        intensity_threshold = np.percentile(results['blurred'], intensity_percentile)
        intracellular_mask = results['blurred'] > intensity_threshold
        intracellular_mask = area_closing(intracellular_mask, 80000, connectivity=1)
        results['intracellular_mask'] = intracellular_mask.copy()
        #self.show_step(intracellular_mask, "Intensity Threshold")
        
        # Step 3: Remove small objects
        intracellular_mask = morphology.remove_small_objects(intracellular_mask, min_size=min_size)
        results['cleaned_mask'] = intracellular_mask.copy()
        #self.show_step(intracellular_mask, "cleaned_mask")
        
        # Step 4: Sobel edge detection
        edges = filters.sobel(intracellular_mask)
        results['sobel_edges'] = edges.copy()
        #self.show_step(intracellular_mask, "sobel_edges")
        
        # Step 5: Canny edge detection on Sobel result
        edges_canny = feature.canny(edges, sigma=0.1)
        edges_float = np.float32(edges_canny) * 255
        results['canny_edges'] = edges_float.copy()
        #self.show_step(intracellular_mask, "canny_edges")
        
        # Step 6: Dilation
        kernel = np.ones((9, 9), np.float32)
        dilated_edges = cv2.dilate(edges_float, kernel, iterations=3)
        results['dilated_edges'] = dilated_edges.copy()
        #self.show_step(intracellular_mask, "dilated_edges")
        
        # Step 7: Blend with original image
        masked_image = cv2.addWeighted(np.float32(img), 0.1, dilated_edges, 1, 0)
        results['final_result'] = masked_image
        #self.show_step(intracellular_mask, "final_result")
        
        self.processed_results = results
        
        # Extract contour from dilated edges
        #self._extract_contour()
        
        return results
    
    
    
    def get_dilated_edges(self):
        """Get the dilated edges mask"""
        return self.processed_results.get('dilated_edges', None)
    
    
    
    def visualize(self, figsize=(15, 10)):
        """Visualize processing steps"""
        if not self.processed_results:
            print("No processed results available!")
            return
        
        steps = ['blurred', 'intracellular_mask','cleaned_mask', 'sobel_edges', 'canny_edges', 
                'dilated_edges', 'final_result']
        
        n_cols = 3
        n_rows = (len(steps) + n_cols - 1) // n_cols
        
        fig, axes = plt.subplots(n_rows, n_cols, figsize=figsize)
        axes = axes.ravel()
        
        for i, step in enumerate(steps):
            if step in self.processed_results:
                if 'mask' in step.lower() or 'binary' in step.lower():
                    axes[i].imshow(self.processed_results[step], cmap='gray')
                else:
                    axes[i].imshow(self.processed_results[step], cmap='binary')
                axes[i].set_title(step.replace('_', ' ').title())
                axes[i].axis('off')
        
        # Hide unused subplots
        for i in range(len(steps), len(axes)):
            axes[i].axis('off')
            
        plt.suptitle(f"Processing Results: {self.image_name}", fontsize=16)
        plt.tight_layout()
        plt.show()

    
    
    
    
processor1 = MembraneAnalyzer()

#processor1.load_image("/Users/davidgomez/Desktop/Ninj1/AbberiorImages/Slide2_3DJanuary/LatHypo/MAX_Overview 70 - Image 1 - 13_37_31.ome.tif")

processor1.load_image("/Users/davidgomez/Desktop/Ninj1/AbberiorImages/ControlSlide3_3D/LatHypo/ControlImages/MAX_Overview 33 - Image 1 - 14_01_18.ome.tif")
processor1.process_image()

processor1.visualize()
    


edges = processor1.get_dilated_edges()

masked_image = cv2.addWeighted(processor1.process_image()["blurred"], 0.1, edges, 1, 0)
plt.imshow(masked_image,cmap='magma')
    


y_coords, x_coords = np.where(edges > 0)

# Your two original images and dilated edges mask
image_ch1 = processor1.process_image()["blurred"]  # Your first channel image

dilated_edges = edges  # Your dilated edges mask

# Step 1: Get pixels where we have edges (dilated_edges > 0)
edge_mask = dilated_edges > 0

# Step 2: Extract intensities from both channels at edge positions
intensities = image_ch1[edge_mask]


# Step 4: Remove extreme values (-1 and 1)
reasonable_intensities = (intensities > 0) & (intensities < 1)  # Exclude -1 and 1
intensities = intensities[reasonable_intensities]


# Step 5: Calculate statistics without extremes
mean = np.mean(intensities) if len(intensities) > 0 else 0
std = np.std(intensities) if len(intensities) > 0 else 0

CV = std/mean

print(f"GIntensity Results:")
print(f"Number of edge pixels: {np.sum(edge_mask)}")

print(f"Mean Intensity: {mean:.3f}")
print(f"Std Intensity: {std:.3f}")
print(f"CV: {CV:.3f}")



# Optional: Create GP map for visualization (keeping extremes for display)
Int_map = np.zeros_like(image_ch1)
Int_map[edge_mask] = std/mean  # Only edge pixels have GP values

# Plot histogram without extremes
plt.figure(figsize=(10, 4))
plt.hist(intensities, bins=50, alpha=0.7, edgecolor='black')
plt.axvline(mean, color='red', linestyle='--', label=f'Mean: {mean:.3f}')
plt.xlabel('Intensity Values (A. U.)')
plt.ylabel('Count')
#plt.title('GP Distribution (Excluding -1 and 1)')
plt.legend()
plt.show()




masked = ma.masked_where(Int_map == 0, Int_map)

alpha = 40.2  
beta = 10  
original_brighter = cv2.convertScaleAbs(processor1.process_image()["original"], alpha=alpha, beta=beta)

# Create the colormap
plt.figure(figsize=(10, 8))

plt.imshow(original_brighter, cmap='magma', alpha=1.0)  # Solid background
plt.imshow(masked, cmap='BrBG', alpha=0.5, vmin=0.0, vmax=1.0)  # Semi-transparent overlay
clb = plt.colorbar(label='Intensity (A. U.)', shrink=0.9)
clb.set_label(label='Intensity (A. U.)', size=26)
clb.ax.tick_params(labelsize=16) 
# plt.title('Membrane GP Values Overlay')
plt.axis('off')
plt.tight_layout()
#plt.savefig('GP_WT_24082025_Slice1Ref.pdf',format='pdf', dpi=100)
plt.show()




    
#     def _extract_contour(self):
#         """Extract contour points from dilated edges"""
#         if 'dilated_edges' not in self.processed_results:
#             return None
        
#         # Threshold to get binary edge mask
#         edge_mask = self.processed_results['dilated_edges'] > 0.5
        
#         # Find contours using OpenCV
#         contours, _ = cv2.findContours(
#             edge_mask.astype(np.uint8), 
#             cv2.RETR_EXTERNAL, 
#             cv2.CHAIN_APPROX_NONE
#         )
        
#         if len(contours) == 0:
#             print("No contours found!")
#             return None
        
#         # Get the longest contour (assuming it's the cell contour)
#         contour = max(contours, key=len)
        
#         # Convert to numpy array and remove singleton dimension
#         contour = contour.squeeze()
        
#         # FIX: OpenCV returns (x, y) coordinates, convert to (y, x) for image indexing
#         if contour.ndim == 2 and contour.shape[1] == 2:
#             # Swap columns: (x, y) -> (y, x)
#             contour = contour[:, [1, 0]]
        
#         # Make sure contour is closed (connect last point to first)
#         if not np.array_equal(contour[0], contour[-1]):
#             contour = np.vstack([contour, contour[0:1]])
        
#         self.contour_points = contour
#         return contour
        
#     def calculate_membrane_intensity(self, channel_image=None):
#         """
#         Calculate intensity along membrane contour
        
#         Parameters:
#         -----------
#         channel_image : ndarray, optional
#             If provided, calculate intensity from this image.
#             If None, uses the processed 'blurred' image.
#         """
#         if self.contour_points is None:
#             print("No contour points available. Run process_image() first.")
#             return None
        
#         if channel_image is None:
#             if 'blurred' in self.processed_results:
#                 channel_image = self.processed_results['blurred']
#             else:
#                 channel_image = self.original_image
        
#         # Get intensity values along the contour
#         intensities = []
#         for point in self.contour_points:
#             # FIX: Points are already in (y, x) format
#             y, x = point[0], point[1]
#             # Ensure coordinates are within bounds
#             if (0 <= y < channel_image.shape[0]) and (0 <= x < channel_image.shape[1]):
#                 intensities.append(channel_image[int(y), int(x)])
#             else:
#                 intensities.append(0)
        
#         self.membrane_intensities = np.array(intensities)
#         return self.membrane_intensities
        
#     def calculate_cv_segment(self, start_point, end_point, channel_image=None, visualize=False):
#         """
#         Calculate coefficient of variation for a specific segment of the membrane
        
#         Parameters:
#         -----------
#         start_point : tuple (y, x) or int
#             Starting point index or coordinate
#         end_point : tuple (y, x) or int
#             Ending point index or coordinate
#         channel_image : ndarray, optional
#             Image to extract intensities from
#         visualize : bool
#             Whether to visualize the selected segment
            
#         Returns:
#         --------
#         dict containing:
#             - cv: coefficient of variation
#             - mean_intensity: mean intensity of segment
#             - std_intensity: standard deviation of intensity
#             - segment_length: number of points in segment
#             - segment_indices: indices of segment points
#         """
#         if self.contour_points is None:
#             print("No contour available!")
#             return None
        
#         # Calculate membrane intensities if not already done
#         if self.membrane_intensities is None:
#             self.calculate_membrane_intensity(channel_image)
        
#         n_points = len(self.contour_points)
        
#         # Convert coordinates to indices if needed
#         if isinstance(start_point, tuple):
#             start_idx = self._find_closest_contour_point(start_point)
#         else:
#             start_idx = start_point % n_points
        
#         if isinstance(end_point, tuple):
#             end_idx = self._find_closest_contour_point(end_point)
#         else:
#             end_idx = end_point % n_points
        
#         # Handle wrap-around for circular contour
#         if end_idx < start_idx:
#             segment_indices = list(range(start_idx, n_points)) + list(range(0, end_idx + 1))
#         else:
#             segment_indices = list(range(start_idx, end_idx + 1))
        
#         # Get intensities for the segment
#         segment_intensities = self.membrane_intensities[segment_indices]
        
#         # Calculate statistics
#         mean_intensity = np.mean(segment_intensities)
#         std_intensity = np.std(segment_intensities)
#         cv = std_intensity / mean_intensity if mean_intensity > 0 else np.nan
        
#         # Store results
#         self.cv_result = {
#             'cv': cv,
#             'mean_intensity': mean_intensity,
#             'std_intensity': std_intensity,
#             'segment_length': len(segment_indices),
#             'segment_indices': segment_indices,
#             'start_idx': start_idx,
#             'end_idx': end_idx,
#             'start_point': self.contour_points[start_idx],
#             'end_point': self.contour_points[end_idx],
#             'segment_intensities': segment_intensities
#         }
        
#         # Visualize if requested
#         if visualize:
#             self._visualize_segment()
        
#         return self.cv_result
    
#     def calculate_cv_entire_membrane(self, channel_image=None):
#         """Calculate CV for the entire membrane"""
#         if self.contour_points is None:
#             return None
        
#         return self.calculate_cv_segment(0, len(self.contour_points)-2, channel_image, visualize=False)
    
#     def _find_closest_contour_point(self, point):
#         """Find the contour point closest to the given coordinate"""
#         if self.contour_points is None:
#             return -1
        
#         # point should be in (y, x) format
#         distances = np.sqrt(np.sum((self.contour_points - np.array(point))**2, axis=1))
#         return np.argmin(distances)
    
#     def _visualize_segment(self):
#         """Visualize the selected membrane segment"""
#         if self.cv_result is None:
#             return
        
#         fig, axes = plt.subplots(2, 2, figsize=(15, 10))
        
#         # 1. Original image with contour and segment highlighted
#         ax1 = axes[0, 0]
#         if 'blurred' in self.processed_results:
#             ax1.imshow(self.processed_results['blurred'], cmap='gray')
#         else:
#             ax1.imshow(self.original_image, cmap='gray')
        
#         # Plot entire contour
#         contour_linewidth = 5.5  # You can change this value
#         if self.contour_points is not None:
#             # FIX: For plotting, we need (x, y) not (y, x)
#             ax1.plot(self.contour_points[:, 1], self.contour_points[:, 0], 
#                     'b-', linewidth=0.5, alpha=0.3, label='Full contour')
#         # Highlight selected segment
#         ax1.plot(segment_points[:, 1], segment_points[:, 0], 
#                 'r-', linewidth=2, label='Selected segment')
        
#         # Get segment points
#         if end_idx < start_idx:
#             segment_points = np.vstack([
#                 self.contour_points[start_idx:],
#                 self.contour_points[:end_idx + 1]
#             ])
#         else:
#             segment_points = self.contour_points[start_idx:end_idx + 1]
        
#         ax1.plot(segment_points[:, 1], segment_points[:, 0], 
#                 'r-', linewidth=2, label='Selected segment')
        
#         # Mark start and end points
#         ax1.scatter(self.cv_result['start_point'][1], self.cv_result['start_point'][0], 
#                    c='green', s=100, marker='o', label='Start')
#         ax1.scatter(self.cv_result['end_point'][1], self.cv_result['end_point'][0], 
#                    c='yellow', s=100, marker='s', label='End')
        
#         # 2. Intensity profile along contour
#         ax2 = axes[0, 1]
#         x_vals = np.arange(len(self.membrane_intensities))
#         ax2.plot(x_vals, self.membrane_intensities, 'b-', alpha=0.5, label='Full contour')
        
#         # Highlight selected segment
#         segment_indices = self.cv_result['segment_indices']
#         ax2.plot(segment_indices, self.cv_result['segment_intensities'], 
#                 'r-', linewidth=2, label='Selected segment')
        
#         ax2.axvline(start_idx, color='green', linestyle='--', label='Start')
#         ax2.axvline(end_idx if end_idx > start_idx else len(self.membrane_intensities)-1, 
#                    color='yellow', linestyle='--', label='End')
        
#         ax2.set_xlabel('Contour Point Index')
#         ax2.set_ylabel('Intensity')
#         ax2.set_title('Intensity Along Contour')
#         ax2.legend()
#         ax2.grid(True, alpha=0.3)
        
#         # 3. Histogram of segment intensities
#         ax3 = axes[1, 0]
#         ax3.hist(self.cv_result['segment_intensities'], bins=30, alpha=0.7, 
#                 edgecolor='black', color='red')
#         ax3.axvline(self.cv_result['mean_intensity'], color='blue', 
#                    linestyle='--', linewidth=2, 
#                    label=f'Mean: {self.cv_result["mean_intensity"]:.3f}')
#         ax3.axvline(self.cv_result['mean_intensity'] + self.cv_result['std_intensity'], 
#                    color='green', linestyle=':', linewidth=1.5)
#         ax3.axvline(self.cv_result['mean_intensity'] - self.cv_result['std_intensity'], 
#                    color='green', linestyle=':', linewidth=1.5, 
#                    label=f'±1 STD: {self.cv_result["std_intensity"]:.3f}')
        
#         ax3.set_xlabel('Intensity')
#         ax3.set_ylabel('Frequency')
#         ax3.set_title('Intensity Distribution in Segment')
#         ax3.legend()
#         ax3.grid(True, alpha=0.3)
        
#         # 4. Text summary
#         ax4 = axes[1, 1]
#         ax4.axis('off')
        
#         summary_text = (
#             f'CV Analysis Results:\n\n'
#             f'• Coefficient of Variation (CV): {self.cv_result["cv"]:.4f}\n'
#             f'• Mean Intensity: {self.cv_result["mean_intensity"]:.3f}\n'
#             f'• Std Intensity: {self.cv_result["std_intensity"]:.3f}\n'
#             f'• Segment Length: {self.cv_result["segment_length"]} points\n'
#             f'• Start Index: {self.cv_result["start_idx"]}\n'
#             f'• End Index: {self.cv_result["end_idx"]}\n\n'
#             f'CV Interpretation:\n'
#             f'• CV < 0.1: Very homogeneous membrane\n'
#             f'• 0.1 ≤ CV < 0.3: Moderately homogeneous\n'
#             f'• 0.3 ≤ CV < 0.5: Variable membrane\n'
#             f'• CV ≥ 0.5: Highly heterogeneous membrane'
#         )
        
#         ax4.text(0.05, 0.95, summary_text, transform=ax4.transAxes,
#                 fontsize=12, verticalalignment='top',
#                 bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))
        
#         plt.suptitle(f'Membrane Intensity CV Analysis: {self.image_name}', fontsize=16)
#         plt.tight_layout()
#         plt.show()
    
#     def interactive_select_segment(self, channel_image=None):
#         """
#         Interactive selection of membrane segment
        
#         Returns:
#         --------
#         Tuple of (start_point, end_point) coordinates
#         """
#         if self.contour_points is None:
#             print("No contour available!")
#             return None
        
#         fig, ax = plt.subplots(figsize=(10, 10))
        
#         if 'blurred' in self.processed_results:
#             ax.imshow(self.processed_results['blurred'], cmap='gray')
#         else:
#             ax.imshow(self.original_image, cmap='gray')
        
#         # Plot contour
#         ax.plot(self.contour_points[:, 1], self.contour_points[:, 0], 
#        'b-', linewidth=0.5, alpha=0.3)
        
#         ax.set_title('Click to select START point, then END point')
#         ax.axis('off')
        
#         # Store click coordinates
#         clicks = []
        
#         def onclick(event):
#             if event.inaxes != ax:
#                 return
            
#             # Get click coordinates
#             y, x = event.ydata, event.xdata
#             clicks.append((y, x))
            
#             # Plot the point
#             if len(clicks) == 1:
#                 color = 'green'
#                 marker = 'o'
#                 label = 'Start'
#             else:
#                 color = 'yellow'
#                 marker = 's'
#                 label = 'End'
            
#             ax.scatter(x, y, c=color, s=100, marker=marker, label=label)
#             ax.legend()
#             plt.draw()
            
#             # When we have two points, calculate CV
#             if len(clicks) == 2:
#                 print(f"\nSelected points:")
#                 print(f"Start: {clicks[0]}")
#                 print(f"End: {clicks[1]}")
                
#                 # Calculate CV for the segment
#                 cv_result = self.calculate_cv_segment(clicks[0], clicks[1], 
#                                                      channel_image, visualize=True)
                
#                 if cv_result:
#                     print(f"\nCV for selected segment: {cv_result['cv']:.4f}")
        
#         # Connect click event
#         cid = fig.canvas.mpl_connect('button_press_event', onclick)
#         plt.show()
        
#         return clicks if len(clicks) >= 2 else None






# # Initialize analyzer with your first channel
# analyzer = MembraneAnalyzer()
# analyzer.load_image("/Users/davidgomez/Desktop/Ninj1/AbberiorImages/Slide3_3DDecember/AS/MAX_AS - Image 1 - 11_53_59.ome.tif")
# analyzer.process_image()

# # Calculate CV for entire membrane
# cv_full = analyzer.calculate_cv_entire_membrane()
# print(f"CV (entire membrane): {cv_full['cv']:.4f}")

# # Interactive selection
# selected_points = analyzer.interactive_select_segment()

# # Or programmatic selection
# cv_segment = analyzer.calculate_cv_segment(
#     start_point=(100, 100),  # y,x coordinates
#     end_point=(200, 150),    # y,x coordinates
#     visualize=True
# )




