"""
MATLAB Preprocessing Results Viewer - Real Results Only
Displays actual MATLAB-generated figures in VS Code using matplotlib
"""

import os
import glob
import matplotlib.pyplot as plt
import matplotlib.image as mpimg
from pathlib import Path

def view_matlab_results():
    """Display all real MATLAB preprocessing figures"""
    
    print("="*70)
    print("  REAL MATLAB PREPROCESSING RESULTS - VS CODE VIEWER")
    print("="*70 + "\n")
    
    # Define paths to check for real results
    figures_path = Path('results/figures')
    backup_path = Path('../Data/PHASE2_PLOTS')
    
    # Check which directory exists and has files
    image_dir = None
    if figures_path.exists() and list(figures_path.glob('*.png')):
        image_dir = figures_path
        print(f"✅ Found results in: {figures_path.absolute()}")
    elif backup_path.exists() and list(backup_path.glob('*.png')):
        image_dir = backup_path
        print(f"✅ Found results in: {backup_path.absolute()}")
    
    if image_dir is None:
        print("❌ NO REAL RESULTS FOUND!")
        print("\n" + "="*70)
        print("  TO GENERATE REAL GRAPHS:")
        print("="*70)
        print("\n1. Run MATLAB preprocessing first:")
        print("   cd matlab_preprocessing")
        print("   matlab -r \"run('preprocess_dreamer.m'); exit\"")
        print("\n2. Then run this viewer again:")
        print("   python view_results.py")
        print("\n" + "="*70)
        return
    
    # Get all PNG files (real results)
    image_files = sorted(glob.glob(str(image_dir / '*.png')))
    
    if not image_files:
        print(f"❌ No PNG files found in {image_dir}")
        print("Run MATLAB preprocessing to generate graphs.")
        return
    
    print(f"✅ Found {len(image_files)} real figures\n")
    
    # Group images by subject
    subjects = {}
    for img_path in image_files:
        filename = os.path.basename(img_path)
        if 'subject' in filename:
            subject_num = filename.split('subject')[1].split('_')[0]
            if subject_num not in subjects:
                subjects[subject_num] = []
            subjects[subject_num].append(img_path)
    
    if not subjects:
        print("⚠ No subject-specific results found in files.")
        # Display all images anyway
        subjects['unknown'] = image_files
    
    # Display images for each subject in VS Code using matplotlib
    for subject_num in sorted(subjects.keys()):
        subject_images = subjects[subject_num]
        
        print("\n" + "="*70)
        print(f"  SUBJECT {subject_num.upper()} - {len(subject_images)} VISUALIZATIONS")
        print("="*70 + "\n")
        
        # Display each image individually for better viewing in VS Code
        for img_path in subject_images:
            filename = os.path.basename(img_path)
            title = filename.replace(f'subject{subject_num}_', '').replace('.png', '')
            title = title.replace('_', ' ').title()
            
            print(f"  📊 Displaying: {title}")
            
            # Load and display the real image
            img = mpimg.imread(img_path)
            
            fig = plt.figure(figsize=(14, 8))
            plt.imshow(img)
            plt.axis('off')
            plt.title(f'Subject {subject_num} - {title}', 
                     fontsize=14, fontweight='bold', pad=15)
            plt.tight_layout()
            plt.show()
    
    print("\n" + "="*70)
    print(f"  ✅ DISPLAYED {len(image_files)} REAL MATLAB RESULTS")
    print("="*70 + "\n")

if __name__ == '__main__':
    view_matlab_results()
