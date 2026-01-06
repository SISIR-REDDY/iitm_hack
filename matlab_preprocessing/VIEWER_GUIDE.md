# 📊 MATLAB Results Viewer Guide

## Overview
After running the MATLAB preprocessing script, you can view all generated visualizations directly in VS Code using three different methods.

## Generated Visualizations

The MATLAB script creates 5 types of visualizations for each subject:

1. **PSD Before vs After 50Hz Notch** - Power spectral density showing removal of power-line noise
2. **ICA Component Scalp Maps** - Independent component topographies for artifact identification
3. **ASR Before vs After Time Series** - Artifact subspace reconstruction effect on noisy segments
4. **CAR Effect** - Common average reference impact on selected channels
5. **Topographic Maps (Theta/Alpha/Beta)** - Spatial distribution of frequency band power across scalp

## Output Locations

All figures are saved to two locations:
- **High-resolution (300 DPI)**: `results/figures/subject##_*.png`
- **Backup**: `Data/PHASE2_PLOTS/subject##_*.png`

## Viewing Methods

### Method 1: Python Viewer (Matplotlib) 🐍

Opens all figures in interactive matplotlib windows grouped by subject.

**Windows:**
```bash
cd matlab_preprocessing
python view_results.py
```

**Advantages:**
- Interactive zoom and pan
- Multiple subjects displayed separately
- Works offline

### Method 2: HTML Gallery (Browser) 🌐

Opens a beautiful interactive gallery in your default browser.

**Windows:**
```bash
VIEW_MATLAB_RESULTS.bat
```

Or manually:
```bash
cd matlab_preprocessing
start view_results.html
```

**Advantages:**
- Beautiful, professional presentation
- Click images to view full-size
- Hover effects
- Organized by subject
- Includes legend explaining each visualization

### Method 3: Direct File Access 📁

Simply navigate to the output folders and open PNG files directly in VS Code:

1. Open Explorer in VS Code (Ctrl+Shift+E)
2. Navigate to `results/figures/`
3. Click any PNG file to view in VS Code's image viewer

**Advantages:**
- Simplest method
- No dependencies
- Built into VS Code

## Quick Start After MATLAB Processing

1. Run MATLAB preprocessing:
   ```matlab
   cd matlab_preprocessing
   run('preprocess_dreamer.m')
   ```

2. View results immediately:
   ```bash
   # Option A: Python viewer
   python matlab_preprocessing/view_results.py
   
   # Option B: HTML gallery
   VIEW_MATLAB_RESULTS.bat
   
   # Option C: Browse files
   # Open results/figures/ in VS Code Explorer
   ```

## Troubleshooting

**No figures found?**
- Ensure MATLAB script completed successfully
- Check that `results/figures/` directory exists
- Verify PNG files were created

**Python viewer not working?**
```bash
pip install matplotlib numpy
```

**HTML gallery not loading images?**
- Open from correct directory
- Check browser console for errors
- Ensure file paths are correct

## File Naming Convention

All files follow this pattern:
```
subject##_<description>.png
```

Examples:
- `subject01_psd_before_after_notch.png`
- `subject01_ica_component_maps.png`
- `subject01_asr_before_after_timeseries.png`
- `subject01_car_effect.png`
- `subject01_topographic_maps_theta_alpha_beta.png`

## Integration with Pipeline

The viewer integrates seamlessly with your testing workflow:

1. **Run MATLAB preprocessing** → Generates figures
2. **Run viewer** → Verify preprocessing quality
3. **Proceed to Phase 3** → Feature extraction

This allows you to visually validate each preprocessing step before continuing with the pipeline!

---

**Pro Tip**: Keep the HTML gallery open while running MATLAB processing on multiple subjects - it auto-refreshes every 5 seconds! 🔄
