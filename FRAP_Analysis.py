"""
FRAP Analysis - Ultra Simple Version
"""

import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
import os
import glob
from scipy.optimize import curve_fit

%matplotlib inline





pre_images = 5

print("Starting FRAP Analysis...")

# Initialize empty DataFrames
pd_Control = pd.DataFrame()
pd_Lat = pd.DataFrame()
pd_Jasp = pd.DataFrame()

def simple_csv_load(filepath):
    """Super simple CSV loading"""
    try:
        # Try multiple encodings
        for encoding in ['utf-16', 'latin-1', 'cp1252']:
            try:
                df = pd.read_csv(filepath, encoding=encoding,skiprows=1)
                print(f"✓ Loaded {os.path.basename(filepath)} with {encoding}")
                return df
            except:
                continue
        return None
    except Exception as e:
        print(f"✗ Failed to load {os.path.basename(filepath)}: {e}")
        return None

# Find files
print("\nLooking for files...")
control_files = sorted(glob.glob("Control_*.csv"))
lat_files = sorted(glob.glob("Lat_*.csv"))
jasp_files = sorted(glob.glob("Jasp_*.csv"))

print(f"Control files: {control_files}")
print(f"Lat files: {lat_files}")
print(f"Jasp files: {jasp_files}")

# Process Control files
print("\nProcessing Control files...")
control_data = []
for file in control_files:
    df = simple_csv_load(file)
    if df is not None and len(df.columns) <= 4:
        # Assume columns: Time, ROI1, ROI2, ROI3
        time = pd.to_numeric(df.iloc[:, 0], errors='coerce').dropna().values
        roi1 = pd.to_numeric(df.iloc[:, 1], errors='coerce').dropna().values
        roi2 = pd.to_numeric(df.iloc[:, 2], errors='coerce').dropna().values
        roi3 = pd.to_numeric(df.iloc[:, 3], errors='coerce').dropna().values
        
        # Get common length
        min_len = min(len(time), len(roi1), len(roi2), len(roi3))
        time = time[:min_len]
        roi1 = roi1[:min_len]
        roi2 = roi2[:min_len]
        roi3 = roi3[:min_len]
        
        # Normalize
        frap_bg = roi1 - roi3
        ref_bg = roi2 - roi3
        normalized = (frap_bg / ref_bg)
        pre_mean = np.mean(normalized[:pre_images])
        normalized = normalized / pre_mean
        
        # Create DataFrame
        file_df = pd.DataFrame({
            'Time_s': time,
            'Normalized_Intensity': normalized,
            'Filename': os.path.basename(file),
            'Condition': 'Control'
        })
        control_data.append(file_df)
        print(f"✓ Processed {os.path.basename(file)}")

# Process Lat files
print("\nProcessing Lat files...")
lat_data = []
for file in lat_files:
    df = simple_csv_load(file)
    if df is not None and len(df.columns) >= 4:
        time = pd.to_numeric(df.iloc[:, 0], errors='coerce').dropna().values
        roi1 = pd.to_numeric(df.iloc[:, 1], errors='coerce').dropna().values
        roi2 = pd.to_numeric(df.iloc[:, 2], errors='coerce').dropna().values
        roi3 = pd.to_numeric(df.iloc[:, 3], errors='coerce').dropna().values
        
        min_len = min(len(time), len(roi1), len(roi2), len(roi3))
        time = time[:min_len]
        roi1 = roi1[:min_len]
        roi2 = roi2[:min_len]
        roi3 = roi3[:min_len]
        
        frap_bg = roi1 - roi3
        ref_bg = roi2 - roi3
        normalized = (frap_bg / ref_bg)
        pre_mean = np.mean(normalized[:pre_images])
        normalized = normalized / pre_mean
        
        file_df = pd.DataFrame({
            'Time_s': time,
            'Normalized_Intensity': normalized,
            'Filename': os.path.basename(file),
            'Condition': 'Latrunculin'
        })
        lat_data.append(file_df)
        print(f"✓ Processed {os.path.basename(file)}")

# Process Jasp files
print("\nProcessing Jasp files...")
jasp_data = []
for file in jasp_files:
    df = simple_csv_load(file)
    if df is not None and len(df.columns) >= 4:
        time = pd.to_numeric(df.iloc[:, 0], errors='coerce').dropna().values
        roi1 = pd.to_numeric(df.iloc[:, 1], errors='coerce').dropna().values
        roi2 = pd.to_numeric(df.iloc[:, 2], errors='coerce').dropna().values
        roi3 = pd.to_numeric(df.iloc[:, 3], errors='coerce').dropna().values
        
        min_len = min(len(time), len(roi1), len(roi2), len(roi3))
        time = time[:min_len]
        roi1 = roi1[:min_len]
        roi2 = roi2[:min_len]
        roi3 = roi3[:min_len]
        
        frap_bg = roi1 - roi3
        ref_bg = roi2 - roi3
        normalized = (frap_bg / ref_bg)
        pre_mean = np.mean(normalized[:pre_images])
        normalized = normalized / pre_mean
        
        file_df = pd.DataFrame({
            'Time_s': time,
            'Normalized_Intensity': normalized,
            'Filename': os.path.basename(file),
            'Condition': 'Jasp'
        })
        jasp_data.append(file_df)
        print(f"✓ Processed {os.path.basename(file)}")

# Create final DataFrames
if control_data:
    pd_Control = pd.concat(control_data, ignore_index=True)
    print(f"\n✓ pd_Control created: {len(pd_Control)} rows from {len(control_data)} files")

if lat_data:
    pd_Lat = pd.concat(lat_data, ignore_index=True)
    print(f"✓ pd_Lat created: {len(pd_Lat)} rows from {len(lat_data)} files")

if jasp_data:
    pd_Jasp = pd.concat(jasp_data, ignore_index=True)
    print(f"✓ pd_Jasp created: {len(pd_Jasp)} rows from {len(jasp_data)} files")

# Check if we have data
if pd_Control.empty and pd_Lat.empty and pd_Jasp.empty:
    print("\n❌ No data was processed. Please check your CSV files.")
    exit()

print("\n" + "="*50)
print("DATA SUMMARY")
print("="*50)

if not pd_Control.empty:
    print(f"\nControl files: {pd_Control['Filename'].unique()}")
    print(f"Control data shape: {pd_Control.shape}")

if not pd_Lat.empty:
    print(f"\nLatrunculin files: {pd_Lat['Filename'].unique()}")
    print(f"Latrunculin data shape: {pd_Lat.shape}")

if not pd_Jasp.empty:
    print(f"\nJasp files: {pd_Jasp['Filename'].unique()}")
    print(f"Jasp data shape: {pd_Jasp.shape}")

# Calculate averages
print("\n" + "="*50)
print("CALCULATING AVERAGES")
print("="*50)

def calculate_averages(df, condition_name):
    if df.empty:
        return None
    
    filenames = df['Filename'].unique()
    print(f"\n{condition_name}: {len(filenames)} files")
    
    # Find common time length
    all_lengths = []
    for filename in filenames:
        file_data = df[df['Filename'] == filename]
        all_lengths.append(len(file_data))
    
    common_length = min(all_lengths)
    print(f"Using {common_length} time points")
    
    # Extract aligned curves
    curves = []
    times = None
    
    for filename in filenames:
        file_data = df[df['Filename'] == filename]
        # Use only the common length
        curve = file_data['Normalized_Intensity'].values[:common_length]
        curves.append(curve)
        if times is None:
            times = file_data['Time_s'].values[:common_length]
    
    curves = np.array(curves)
    
    return {
        'time': times,
        'mean': np.mean(curves, axis=0),
        'std': np.std(curves, axis=0),
        'n': len(curves),
        'condition': condition_name
    }

# Calculate averages for each condition
averages = {}

if not pd_Control.empty:
    control_avg = calculate_averages(pd_Control, "Control")
    if control_avg:
        averages['Control'] = control_avg
    df_control = pd.DataFrame(zip(control_avg['time'],control_avg['mean']),columns=['time','mean'])
    df_control.to_csv('control.csv')
if not pd_Lat.empty:
    lat_avg = calculate_averages(pd_Lat, "Latrunculin")
    if lat_avg:
        averages['Latrunculin'] = lat_avg
    df_lat = pd.DataFrame(zip(lat_avg['time'],lat_avg['mean']),columns=['time','mean'])
    df_lat.to_csv('latrinculin.csv')

if not pd_Jasp.empty:
    jasp_avg = calculate_averages(pd_Jasp, "Jasp")
    if jasp_avg:
        averages['Jasp'] = jasp_avg
    df_jasp = pd.DataFrame(zip(jasp_avg['time'],jasp_avg['mean']),columns=['time','mean'])
    df_jasp.to_csv('jasp.csv')

# Fit exponential curves
print("\n" + "="*50)
print("FITTING EXPONENTIAL CURVES")
print("="*50)



#df_lat = pd.DataFrame(zip(lat_avg['time'],lat_avg['mean']),columns=['time','mean'])
#df_jasp = pd.DataFrame(zip(jasp_avg['time'],jasp_avg['mean']),columns=['time','mean'])


#df_control.to_csv('control.csv')
#df_lat.to_csv('latrinculin.csv')
#df_jasp.to_csv('jasp.csv')



def fit_exponential(time, data):
    def recovery_func(t, A, tau, y0):
        return A * (1 - np.exp(-t/tau)) + y0
    
    try:
        # Find bleaching point
        bleach_idx = np.argmin(data[:len(data)//2])
        bleach_time = time[bleach_idx]
        
        # Fit from bleaching point
        t_fit = time[bleach_idx:] - bleach_time
        data_fit = data[bleach_idx:]
        
        # Initial guess
        p0 = [1.0 - data_fit[0], 10.0, data_fit[0]]
        
        popt, _ = curve_fit(recovery_func, t_fit, data_fit, p0=p0, maxfev=5000)
        
        A, tau, y0 = popt
        t_half = tau * np.log(2)
        mobile_frac = A / (1 - y0) if (1 - y0) > 0 else A
        
        fit_curve = recovery_func(t_fit, *popt)
        
        return {
            'success': True,
            't_half': t_half,
            'mobile_fraction': mobile_frac,
            'tau': tau,
            'fit_curve': fit_curve,
            't_fit': t_fit,
            'bleach_time': bleach_time
        }
    except:
        return {'success': False}

fits = {}

for condition, avg_data in averages.items():
    print(f"\nFitting {condition}...")
    fit_result = fit_exponential(avg_data['time'], avg_data['mean'])
    if fit_result['success']:
        fits[condition] = fit_result
        print(f"✓ t½: {fit_result['t_half']:.1f}s, Mobile: {fit_result['mobile_fraction']:.2f}")
    else:
        print("✗ Fit failed")

# Plot results
print("\n" + "="*50)
print("PLOTTING RESULTS")
print("="*50)

plt.figure(figsize=(12, 8))

colors = {'Control': 'blue', 'Latrunculin': 'red', 'Jasp': 'green'}

# Plot average ± SD with fits
for condition, avg_data in averages.items():
    color = colors[condition]
    
    # Plot average ± SD
    plt.plot(avg_data['time'], avg_data['mean'], color=color, linewidth=3, 
             label=f'{condition} (n={avg_data["n"]})')
    plt.fill_between(avg_data['time'], 
                    avg_data['mean'] - avg_data['std'],
                    avg_data['mean'] + avg_data['std'],
                    color=color, alpha=0.2)
    
    # Plot fit if available
    if condition in fits and fits[condition]['success']:
        fit_data = fits[condition]
        fit_times = avg_data['time'][len(avg_data['time']) - len(fit_data['fit_curve']):]
        plt.plot(fit_times, fit_data['fit_curve'], '--', 
                color='black', linewidth=2, label=f'{condition} fit')

plt.xlabel('Time (s)')
plt.ylabel('Normalized Intensity')
plt.title('FRAP Recovery - Average ± SD with Exponential Fits')
plt.legend()
plt.grid(True, alpha=0.3)
plt.ylim(0, 1.2)
plt.tight_layout()
plt.show()

# Print final summary
print("\n" + "="*60)
print("FINAL RESULTS")
print("="*60)

for condition, avg_data in averages.items():
    print(f"\n{condition}:")
    print(f"  Files: {avg_data['n']}")
    if condition in fits and fits[condition]['success']:
        fit_data = fits[condition]
        print(f"  Half-recovery time: {fit_data['t_half']:.1f} s")
        print(f"  Mobile fraction: {fit_data['mobile_fraction']:.3f}")
        print(f"  Time constant: {fit_data['tau']:.1f} s")

print(f"\n✅ Analysis complete!")
print(f"DataFrames available: pd_Control, pd_Lat, pd_Jasp")










def frap_fit_constrained(time, normalized_mean):
    """
    FRAP exponential fit with constraints to prevent mobile fraction > 1
    """
    
    def frap_recovery(t, A, tau):
        """Exponential recovery function with fixed y0"""
        return A * (1 - np.exp(-t/tau)) + y0_fixed
    
    # Find bleaching point and minimum value
    first_half = len(normalized_mean) // 2
    bleach_frame = np.argmin(normalized_mean[:first_half])
    bleach_time = time[bleach_frame]
    y0_fixed = normalized_mean[bleach_frame]  # Minimum experimental value
    
    # Check final recovery level
    final_recovery = normalized_mean[-1]
    print(f"Bleaching at t = {bleach_time:.1f}s, y₀ = {y0_fixed:.3f}")
    print(f"Final recovery level: {final_recovery:.3f}")
    
    # Data for fitting
    t_fit = time[bleach_frame:] - bleach_time
    data_fit = normalized_mean[bleach_frame:]
    
    # Calculate maximum possible A (can't exceed final recovery)
    max_A = final_recovery - y0_fixed
    
    # Calculate theoretical maximum for A (can't exceed 1 - y0)
    theoretical_max_A = 1.0 - y0_fixed
    
    # Initial parameters
    A_guess = min(max_A, theoretical_max_A)  # Use the smaller bound
    tau_guess = 10.0
    
    # Different fitting strategies based on the data
    if final_recovery > 1.0:
        print("WARNING: Final recovery > 1 (above pre-bleach level)")
        print(f"This suggests: active transport or fluorescence increase during experiment")
        print("Recovery AMPLITUDE is constrained, but MOBILE FRACTION will be capped at 1.0\n")
        
        # Constraint: A cannot exceed (1 - y0)
        bounds = ([0.01, 0.1], [theoretical_max_A, 1000])
        
    elif final_recovery < y0_fixed:
        print("WARNING: No significant recovery detected")
        print("Mobile fraction will be set to 0\n")
        return {'fit_success': False}, None, None
        
    else:
        # Normal case: constrain A between 0 and final recovery
        bounds = ([0.01, 0.1], [max_A, 1000])
    
    try:
        # Perform fitting
        popt, pcov = curve_fit(frap_recovery, t_fit, data_fit, 
                              p0=[A_guess, tau_guess], 
                              bounds=bounds, maxfev=5000)
        A, tau = popt
        
        # Calculate mobile fraction with cap at 1.0
        theoretical_max = 1.0 - y0_fixed
        mobile_fraction = min(A / theoretical_max, 1.0) if theoretical_max > 0 else 0
        
        # Additional parameters
        t_half = tau * np.log(2)
        immobile_fraction = 1 - mobile_fraction
        
        # Generate fitted curve
        fit_curve = frap_recovery(t_fit, A, tau)
        
        # Calculate R-squared
        residuals = data_fit - fit_curve
        ss_res = np.sum(residuals**2)
        ss_tot = np.sum((data_fit - np.mean(data_fit))**2)
        r_squared = 1 - (ss_res / ss_tot) if ss_tot != 0 else 0
        
        fit_params = {
            'A': A,                      # Recovery amplitude
            'tau': tau,                  # Time constant (s)
            'y0': y0_fixed,              # Fixed minimum value
            't_half': t_half,            # Half-recovery time (s)
            'mobile_fraction': mobile_fraction,
            'immobile_fraction': immobile_fraction,
            'final_recovery': final_recovery,
            'bleach_time': bleach_time,
            'r_squared': r_squared,
            'fit_success': True,
            'recovery_above_prebleach': final_recovery > 1.0
        }
        
        return fit_params, fit_curve, t_fit
        
    except Exception as e:
        print(f"Fitting failed: {e}")
        return {'fit_success': False}, None, None

def calculate_mobile_fraction_robust(normalized_mean, y0):
    """
    Calculate mobile fraction without fitting (alternative method)
    """
    final_value = normalized_mean[-1]
    
    # Clip to reasonable range
    final_value_clipped = min(final_value, 1.0)
    
    # Standard calculation
    mobile_frac = (final_value_clipped - y0) / (1 - y0) if (1 - y0) > 0 else 0
    
    return max(0, min(1, mobile_frac))  # Force between 0 and 1






line_styles = ['-', '--', ':', '-.', '-', '--', '-.', ':', '-', '--', '-.', ':', '-', '--', '-.']



# for i in range(5):
#     plt.plot(time,pd_Control['Normalized_Intensity'][(i*len(time)):(i*len(time))+len(time)],label=i)
#     print(i)
# plt.legend(loc='upper left',ncols=1,frameon=False)



#pd_Lat
#pd_Jasp
#pd_Control


fig, ax = plt.subplots(figsize=(6.5, 4.5))  # Larger figure to accommodate legend


for i in range(8):
    y = np.array(pd_Jasp['Normalized_Intensity'][(i*len(time)):(i*len(time))+len(time)])
    
    plt.plot(time,y,label=i)
    fit_result = frap_fit_constrained(time, y)
    
    fit_times = time[len(time) - len(fit_result[2]):] 
    plt.plot(fit_times, fit_result[1], linestyle = line_styles[i], 
                     color='black', linewidth=2)

    
    print(fit_result[0]['t_half'],fit_result[0]['mobile_fraction'],i)




# Labels and layout
ax.spines[['right', 'top']].set_visible(False)
ax.set_ylim([-0.0, 2.2])
ax.set_xlim([-0.0, 350])
plt.legend(loc='upper left',ncols=1,frameon=False)
plt.ylabel('FRAP',fontsize=18)
plt.yticks(fontsize=16)
plt.xticks(fontsize=16)
plt.xlabel('Time (sec)',fontsize=18)

plt.tight_layout()

# Save as high-res image
#plt.savefig('FRAP_10x10ROI.pdf',format='pdf', dpi=100)
plt.show()













