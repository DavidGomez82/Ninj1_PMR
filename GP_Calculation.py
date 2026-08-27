import numpy as np
import matplotlib.pyplot as plt
from skimage import io, morphology, filters, feature
import cv2
import os
from pathlib import Path
from matplotlib.colors import LinearSegmentedColormap
import tifffile as tiff
from skimage.segmentation import watershed
from skimage.feature import peak_local_max
from skimage.morphology import area_closing


%matplotlib inline



class MembraneProcessor:
    def __init__(self):
        self.original_image = None
        self.processed_results = {}
    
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
    
    # def process_image(self, intensity_percentile=97, min_hole_size=4000):
    #     """Process the loaded image"""
    #     if self.original_image is None:
    #         print("No image loaded!")
    #         return None
        
    #     img = self.original_image
        
    #     results = {}
        
    #     results = {'original': img.copy()}
    #     # Step 1: Gaussian blur
    #     results['blurred'] = cv2.GaussianBlur(img, (15,15), 7)
        
    #     # Step 2: Intensity thresholding
    #     intensity_threshold = np.percentile(results['blurred'], intensity_percentile)
    #     intracellular_mask = results['blurred'] > intensity_threshold
    #     results['initial_mask'] = intracellular_mask.copy()
        
    #     # Step 3: Remove small objects
    #     intracellular_mask = morphology.remove_small_objects(intracellular_mask, min_size=200)
    #     results['cleaned_mask'] = intracellular_mask.copy()
        
    #     # Step 4: Remove membrane regions
    #     results['non_membrane'] = results['blurred'].copy()
    #     results['non_membrane'][intracellular_mask] = 0
        
    #     # Step 5: Otsu thresholding
    #     thresh_value = filters.threshold_otsu(results['non_membrane'])
    #     thresh = results['non_membrane'] > thresh_value
    #     results['otsu_mask'] = thresh.copy()
        
    #     # Step 6: Remove small objects again
    #     intracellular_mask = morphology.remove_small_objects(thresh, min_size=400)
    #     results['final_binary'] = intracellular_mask.copy()
        
    #     # Step 7: Remove small holes
    #     binary_filled = morphology.remove_small_holes(intracellular_mask, area_threshold=min_hole_size)
    #     results['filled_mask'] = binary_filled.copy()
        
    #     # Step 8: Canny edge detection
    #     edges = feature.canny(binary_filled, sigma=0.0)
    #     results['edges_initial'] = edges.copy()
        
    #     # Step 9: Second Canny edge detection
    #     edges_float = np.float32(feature.canny(edges, sigma=0.1) * 255)
    #     results['edges_enhanced'] = edges_float.copy()
        
    #     # Step 10: Dilation
    #     kernel = np.ones((4, 4), np.float32)
    #     results['dilated_edges'] = cv2.dilate(edges_float, kernel, iterations=1)
        
    #     # Step 11: Blend with original
    #     results['final_result'] = cv2.addWeighted(results['blurred'], 0.1, results['dilated_edges'], 1, 0)
        
    #     self.processed_results = results
    #     return results
    
    
    def process_image(self, intensity_percentile=68, min_size=1500):
        """Process the loaded image using the provided pipeline"""
        if self.original_image is None:
            print("No image loaded!")
            return None
        
        img = self.original_image
        results = {'original': img.copy()}
        
        # Step 1: Gaussian blur
        results['blurred'] = cv2.GaussianBlur(img, (9, 9), 7)
        
        # Step 2: Otsu thresholding
        # threshold = filters.threshold_otsu(results['blurred'])
        # mask = results['blurred'] > threshold
        # results['otsu_mask'] = mask.copy()
        
        # Step 3: Intensity thresholding
        intensity_threshold = np.percentile(results['blurred'], intensity_percentile)
        intracellular_mask = results['blurred'] > intensity_threshold
        intracellular_mask = area_closing(intracellular_mask, 80000, connectivity=1)
        results['intracellular_mask'] = intracellular_mask.copy()
        
        # Step 4: Remove small objects
        intracellular_mask = morphology.remove_small_objects(intracellular_mask, min_size=min_size)
        results['cleaned_mask'] = intracellular_mask.copy()
        
        # Step 5: Sobel edge detection
        edges = filters.sobel(intracellular_mask)
        results['sobel_edges'] = edges.copy()
        
        # Step 6: Canny edge detection on Sobel result
        edges_canny = feature.canny(edges, sigma=0.1)
        edges_float = np.float32(edges_canny) * 255
        results['canny_edges'] = edges_float.copy()
        
        # Step 7: Dilation
        kernel = np.ones((3, 3), np.float32)
        dilated_edges = cv2.dilate(edges_float, kernel, iterations=1)
        results['dilated_edges'] = dilated_edges.copy()
        
        # Step 8: Blend with original image
        masked_image = cv2.addWeighted(np.float32(img), 0.1, dilated_edges, 1, 0)
        results['final_result'] = masked_image
        
        self.processed_results = results
        return results


        
    def get_dilated_edges(self):
        """Get the dilated edges mask"""
        return self.processed_results.get('dilated_edges', None)
    
    def visualize(self, figsize=(15, 10)):
        """Visualize processing steps"""
        if not self.processed_results:
            print("No processed results available!")
            return
        
        steps = ['blurred', 'initial_mask', 'cleaned_mask', 'non_membrane', 
                'otsu_mask', 'final_binary', 'filled_mask', 'dilated_edges', 'final_result']
        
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

# Example 1: Process a single image
def process_single_image(image_path):
    """Process one image independently"""
    processor = MembraneProcessor()
    
    if processor.load_image(image_path):
        results = processor.process_image()
        dilated_edges = processor.get_dilated_edges()
        processor.visualize()
        
        return processor, dilated_edges
    return None, None



processor1 = MembraneProcessor()
# processor1.load_image("/Users/davidgomez/Desktop/SirActin/Prodan/Control_04092025/TimeZ3/ch10000.tif")
processor1.load_image("/Users/davidgomez/Desktop/SirActin/Prodan/WT_24082025/Slice1Ref/ch1-001.tif")
#processor1.load_image("/Users/davidgomez/Desktop/SirActin/Prodan/WT_22082025/Ref/Time/ch10008.tif")
processor1.process_image()

processor1.visualize()









processor2 = MembraneProcessor()
# processor2.load_image("/Users/davidgomez/Desktop/SirActin/Prodan/Control_04092025/TimeZ3/ch20000.tif")
processor2.load_image("/Users/davidgomez/Desktop/SirActin/Prodan/WT_24082025/Slice1Ref/ch2-001.tif")
#processor2.load_image("/Users/davidgomez/Desktop/SirActin/Prodan/WT_22082025/Ref/Time/ch20008.tif")
processor2.process_image()



edges = processor1.get_dilated_edges()

masked_image = cv2.addWeighted(processor1.process_image()["blurred"], 0.1, edges, 1, 0)
plt.imshow(masked_image,cmap='magma')


# Method 1: Simple - Get intensities where dilated_edges has values
# Find coordinates where dilated_edges has non-zero values
y_coords, x_coords = np.where(edges > 0)

# Your two original images and dilated edges mask
image_ch1 = processor1.process_image()["blurred"]  # Your first channel image
image_ch2 = processor2.process_image()["blurred"]  # Your second channel image  
dilated_edges = edges  # Your dilated edges mask

# Step 1: Get pixels where we have edges (dilated_edges > 0)
edge_mask = dilated_edges > 0

# Step 2: Extract intensities from both channels at edge positions
ch1_intensities = image_ch1[edge_mask]
ch2_intensities = image_ch2[edge_mask]

# Step 3: Calculate GP for each pixel
numerator = ch1_intensities - ch2_intensities
denominator = ch1_intensities + ch2_intensities

# Avoid division by zero
gp_values = np.zeros_like(numerator)
valid_pixels = denominator > 0
gp_values[valid_pixels] = numerator[valid_pixels] / denominator[valid_pixels]

# Step 4: Remove extreme values (-1 and 1)
reasonable_gp_mask = (gp_values > -1) & (gp_values < 1)  # Exclude -1 and 1
reasonable_gp_values = gp_values[reasonable_gp_mask]

# Step 5: Calculate statistics without extremes
mean_gp = np.mean(reasonable_gp_values) if len(reasonable_gp_values) > 0 else 0
std_gp = np.std(reasonable_gp_values) if len(reasonable_gp_values) > 0 else 0

print(f"Generalized Polarization (GP) Results:")
print(f"Number of edge pixels: {np.sum(edge_mask)}")
print(f"Valid pixels (non-zero denominator): {np.sum(valid_pixels)}")
print(f"Pixels after removing extremes: {len(reasonable_gp_values)}")
print(f"Mean GP: {mean_gp:.3f}")
print(f"Std GP: {std_gp:.3f}")
print(f"GP range: {np.min(reasonable_gp_values):.3f} to {np.max(reasonable_gp_values):.3f}")

# Optional: Create GP map for visualization (keeping extremes for display)
gp_map = np.zeros_like(image_ch1)
gp_map[edge_mask] = gp_values  # Only edge pixels have GP values

# Plot histogram without extremes
plt.figure(figsize=(10, 4))
plt.hist(reasonable_gp_values, bins=50, alpha=0.7, edgecolor='black')
plt.axvline(mean_gp, color='red', linestyle='--', label=f'Mean: {mean_gp:.3f}')
plt.xlabel('GP Value (extremes removed)')
plt.ylabel('Count')
plt.title('GP Distribution (Excluding -1 and 1)')
plt.legend()
plt.show()




gp_map = np.zeros_like(image_ch1)  # Start with all zeros

# Get membrane pixels from dilated edges
membrane_mask = dilated_edges > 0

# Calculate GP only for membrane pixels
ch1_membrane = image_ch1[membrane_mask]
ch2_membrane = image_ch2[membrane_mask]

# GP = (I_ch1 - I_ch2) / (I_ch1 + I_ch2)
numerator = ch1_membrane - ch2_membrane
denominator = ch1_membrane + ch2_membrane

# Avoid division by zero
valid_mask = denominator > 0
gp_values = np.zeros_like(numerator)
gp_values[valid_mask] = numerator[valid_mask] / denominator[valid_mask]

# Assign GP values to membrane regions
gp_map[membrane_mask] = gp_values

gp_masked = ma.masked_where(gp_map == 0, gp_map)


alpha = 40.2  
beta = 10  
original_brighter = cv2.convertScaleAbs(processor1.process_image()["original"], alpha=alpha, beta=beta)

# Create the colormap
plt.figure(figsize=(10, 8))

plt.imshow(original_brighter, cmap='magma', alpha=1.0)  # Solid background
plt.imshow(gp_masked, cmap='BrBG', alpha=0.5, vmin=-1.0, vmax=1.0)  # Semi-transparent overlay
clb = plt.colorbar(label='GP Value', shrink=0.9)
clb.set_label(label='GP', size=26)
clb.ax.tick_params(labelsize=16) 
# plt.title('Membrane GP Values Overlay')
plt.axis('off')
plt.tight_layout()
plt.savefig('GP_WT_24082025_Slice1Ref.pdf',format='pdf', dpi=100)
plt.show()



path = "/Users/davidgomez/Desktop/SirActin/Prodan/Control_04092025/TimeZ3/"
ch1_images = [path+"ch10000.tif",path+"ch10001.tif",path+"ch10002.tif",path+"ch10003.tif",path+"ch10004.tif",path+"ch10005.tif",path+"ch10006.tif",path+"ch10007.tif",path+"ch10008.tif"]
ch2_images = [path+"ch20000.tif",path+"ch20001.tif",path+"ch20002.tif",path+"ch20003.tif",path+"ch20004.tif",path+"ch20005.tif",path+"ch20006.tif",path+"ch20007.tif",path+"ch20008.tif"]

gp_means = []

for i in range(len(ch1_images)):
    # Process both channels
    proc1 = MembraneProcessor()
    proc1.load_image(ch1_images[i])
    proc1.process_image()
    
    proc2 = MembraneProcessor()  
    proc2.load_image(ch2_images[i])
    proc2.process_image()
    
    # Calculate GP
    if ch1_images[i] == path+"ch10000.tif":
        edges = proc1.get_dilated_edges()
    else:
        edges = proc2.get_dilated_edges()
        
    ch1_blur = proc1.process_image()["blurred"]
    ch2_blur = proc2.process_image()["blurred"]
    
    mask = edges > 0
    gp_vals = (ch1_blur[mask] - ch2_blur[mask]) / (ch1_blur[mask] + ch2_blur[mask] + 1e-8)
    gp_means.append(np.mean(gp_vals))
    
    print(f"Time {i+1}: GP = {gp_means[-1]:.3f}")

# Plot GP over time
plt.plot(range(1, len(gp_means)+1), gp_means, 'o-')
plt.xlabel('Time Point')
plt.ylabel('Mean GP')
#plt.title('GP Over Time')
plt.show()

print(gp_means)


masked_image = cv2.addWeighted(processor2.process_image()["blurred"], 0.5, edges, 1, 0)
plt.imshow(masked_image,cmap='magma')
