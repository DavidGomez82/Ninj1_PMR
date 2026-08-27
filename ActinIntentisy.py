import numpy as np
import tifffile as tiff
import matplotlib.pyplot as plt
import os
import glob
from natsort import natsorted

%matplotlib inline

def calculate_mean_intensity_zstack(image_folder, file_pattern="*.tif"):
    """
    Calculate mean intensity for each z-slice from individual image files
    """
    # Find and sort all image files
    file_paths = glob.glob(os.path.join(image_folder, file_pattern))
    file_paths = natsorted(file_paths)
    
    if not file_paths:
        raise ValueError(f"No files found matching pattern: {file_pattern}")
    
    print(f"Found {len(file_paths)} image files")
    
    # Initialize results
    mean_intensities = []
    z_positions = []
    filenames = []
    
    # Process each image
    for i, file_path in enumerate(file_paths):
        # Load image
        image = tiff.imread(file_path)
        
        # Calculate mean intensity
        mean_intensity = np.mean(image)
        
        # Store results
        mean_intensities.append(mean_intensity)
        z_positions.append(i)
        filenames.append(os.path.basename(file_path))
        
        print(f"Slice {i}: {os.path.basename(file_path)} - Mean intensity: {mean_intensity:.2f}")
    
    return z_positions, mean_intensities, filenames

def plot_intensity_vs_z(z_positions, mean_intensities):
    """
    Plot mean intensity vs z-slice position
    """
    plt.figure(figsize=(10, 6))
    plt.plot(z_positions, mean_intensities, 'bo-', linewidth=2, markersize=6)
    plt.xlabel('Z-slice position')
    plt.ylabel('Mean Intensity')
    plt.title('SiR-actin Mean Intensity vs Z-position')
    plt.grid(True, alpha=0.3)
    
    # Find and mark the slice with maximum intensity
    max_idx = np.argmax(mean_intensities)
    plt.plot(z_positions[max_idx], mean_intensities[max_idx], 'ro', markersize=8, 
             label=f'Max at z={z_positions[max_idx]}')
    plt.legend()
    
    plt.tight_layout()
    plt.savefig('intensity_vs_z.png', dpi=150, bbox_inches='tight')
    plt.show()

def save_results(z_positions, mean_intensities, filenames, output_file='intensity_results.csv'):
    """
    Save results to CSV file
    """
    import pandas as pd
    
    results = pd.DataFrame({
        'z_slice': z_positions,
        'filename': filenames,
        'mean_intensity': mean_intensities
    })
    
    results.to_csv(output_file, index=False)
    print(f"Results saved to {output_file}")

# Main execution
if __name__ == "__main__":
    # Configuration - UPDATE THESE PATHS
    image_folder = "/Users/davidgomez/Desktop/SirActin/Ezrin/04072026/464WT/1"  # Folder containing your 41 images
    #image_folder = "/Users/davidgomez/Desktop/SirActin/Prodan/WT_24082025/Actin8"  # Folder containing your 41 images
    #image_folder = "/Users/davidgomez/Desktop/SirActin/Prodan/WT_24082025/Actin1"  # Folder containing your 41 images
    file_pattern = "*.tif"  # Change if needed (e.g., "*.png", "*.jpg")
    
    try:
        # Calculate mean intensities
        z_positions, mean_intensities, filenames = calculate_mean_intensity_zstack(image_folder, file_pattern)
        
        # Print summary
        print(f"\n=== SUMMARY ===")
        print(f"Total slices analyzed: {len(z_positions)}")
        print(f"Average intensity: {np.mean(mean_intensities):.2f}")
        print(f"Maximum intensity at slice {np.argmax(mean_intensities)}: {np.max(mean_intensities):.2f}")
        print(f"Minimum intensity at slice {np.argmin(mean_intensities)}: {np.min(mean_intensities):.2f}")
        
        # Plot results
        plot_intensity_vs_z(z_positions, mean_intensities)
        
        # Save results
        save_results(z_positions, mean_intensities, filenames)
        
    except Exception as e:
        print(f"Error: {e}")