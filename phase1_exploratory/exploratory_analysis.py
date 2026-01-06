"""
Phase 1: Exploratory Analysis of DREAMER Dataset
=================================================
Analyzes the Valence-Arousal-Dominance (VAD) emotional dimensions
and generates visualizations for the circumplex model of affect.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
from pathlib import Path

# Set plot style
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 8)
plt.rcParams['font.size'] = 10

# Define paths
DATA_DIR = Path(__file__).parent.parent / "Data"
LABELS_PATH = DATA_DIR / "RAW_3D_DATASET" / "labels.csv"
OUTPUT_DIR = DATA_DIR / "PHASE1_PLOTS"

# Create output directory
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

def load_data():
    """Load the labels dataset."""
    print("\n" + "="*60)
    print("PHASE 1: EXPLORATORY ANALYSIS OF DREAMER DATASET")
    print("="*60)
    print(f"\nLoading data from: {LABELS_PATH}")
    
    df = pd.read_csv(LABELS_PATH)
    print(f"Dataset shape: {df.shape}")
    print(f"Columns: {list(df.columns)}")
    print(f"\nFirst few rows:")
    print(df.head())
    
    return df

def calculate_statistics(df):
    """Calculate comprehensive statistics for VAD dimensions."""
    print("\n" + "="*60)
    print("DESCRIPTIVE STATISTICS")
    print("="*60)
    
    dimensions = ['valence', 'arousal', 'dominance']
    
    for dim in dimensions:
        print(f"\n{dim.upper()}:")
        print(f"  Mean:     {df[dim].mean():.4f}")
        print(f"  Median:   {df[dim].median():.4f}")
        print(f"  Std Dev:  {df[dim].std():.4f}")
        print(f"  Min:      {df[dim].min():.4f}")
        print(f"  Max:      {df[dim].max():.4f}")
        print(f"  Skewness: {stats.skew(df[dim]):.4f}")
        print(f"  Kurtosis: {stats.kurtosis(df[dim]):.4f}")

def calculate_correlations(df):
    """Calculate correlation statistics between VAD dimensions."""
    print("\n" + "="*60)
    print("CORRELATION ANALYSIS")
    print("="*60)
    
    dimensions = ['valence', 'arousal', 'dominance']
    
    print("\nPEARSON CORRELATIONS:")
    for i, dim1 in enumerate(dimensions):
        for dim2 in dimensions[i+1:]:
            r, p = stats.pearsonr(df[dim1], df[dim2])
            sig = "***" if p < 0.001 else "**" if p < 0.01 else "*" if p < 0.05 else "ns"
            print(f"  {dim1.capitalize()} vs {dim2.capitalize()}: r = {r:7.4f}, p = {p:.4e} {sig}")
    
    print("\nSPEARMAN CORRELATIONS:")
    for i, dim1 in enumerate(dimensions):
        for dim2 in dimensions[i+1:]:
            rho, p = stats.spearmanr(df[dim1], df[dim2])
            sig = "***" if p < 0.001 else "**" if p < 0.01 else "*" if p < 0.05 else "ns"
            print(f"  {dim1.capitalize()} vs {dim2.capitalize()}: ρ = {rho:7.4f}, p = {p:.4e} {sig}")

def plot_circumplex_model(df):
    """Create circumplex model plot (arousal vs valence)."""
    print("\n" + "="*60)
    print("GENERATING CIRCUMPLEX MODEL PLOT")
    print("="*60)
    
    fig, ax = plt.subplots(figsize=(10, 10))
    
    # Get data
    valence = df['valence'].values
    arousal = df['arousal'].values
    
    # Create scatter plot with transparency
    scatter = ax.scatter(valence, arousal, alpha=0.5, s=50, c='steelblue', edgecolors='black', linewidth=0.5)
    
    # Add quadrant lines
    v_mid = valence.mean()
    a_mid = arousal.mean()
    ax.axhline(y=a_mid, color='red', linestyle='--', linewidth=2, alpha=0.7)
    ax.axvline(x=v_mid, color='red', linestyle='--', linewidth=2, alpha=0.7)
    
    # Label quadrants
    offset_x = (valence.max() - valence.min()) * 0.05
    offset_y = (arousal.max() - arousal.min()) * 0.05
    
    # Calculate quadrant counts
    q1 = np.sum((valence > v_mid) & (arousal > a_mid))  # Excitement
    q2 = np.sum((valence < v_mid) & (arousal > a_mid))  # Distress
    q3 = np.sum((valence < v_mid) & (arousal < a_mid))  # Depression
    q4 = np.sum((valence > v_mid) & (arousal < a_mid))  # Contentment
    
    total = len(df)
    
    ax.text(valence.max() - offset_x, arousal.max() - offset_y, 
            f'Excitement\n(High V, High A)\nn={q1} ({q1/total*100:.1f}%)',
            ha='right', va='top', fontsize=11, fontweight='bold',
            bbox=dict(boxstyle='round', facecolor='yellow', alpha=0.7))
    
    ax.text(valence.min() + offset_x, arousal.max() - offset_y,
            f'Distress\n(Low V, High A)\nn={q2} ({q2/total*100:.1f}%)',
            ha='left', va='top', fontsize=11, fontweight='bold',
            bbox=dict(boxstyle='round', facecolor='orange', alpha=0.7))
    
    ax.text(valence.min() + offset_x, arousal.min() + offset_y,
            f'Depression\n(Low V, Low A)\nn={q3} ({q3/total*100:.1f}%)',
            ha='left', va='bottom', fontsize=11, fontweight='bold',
            bbox=dict(boxstyle='round', facecolor='lightblue', alpha=0.7))
    
    ax.text(valence.max() - offset_x, arousal.min() + offset_y,
            f'Contentment\n(High V, Low A)\nn={q4} ({q4/total*100:.1f}%)',
            ha='right', va='bottom', fontsize=11, fontweight='bold',
            bbox=dict(boxstyle='round', facecolor='lightgreen', alpha=0.7))
    
    ax.set_xlabel('Valence (Negative ← → Positive)', fontsize=14, fontweight='bold')
    ax.set_ylabel('Arousal (Calm ← → Excited)', fontsize=14, fontweight='bold')
    ax.set_title('Circumplex Model of Affect\nValence-Arousal Distribution', 
                 fontsize=16, fontweight='bold', pad=20)
    ax.grid(True, alpha=0.3)
    
    # Add statistics text
    stats_text = f'Total samples: {total}\nMean Valence: {v_mid:.3f}\nMean Arousal: {a_mid:.3f}'
    ax.text(0.02, 0.98, stats_text, transform=ax.transAxes,
            verticalalignment='top', fontsize=10,
            bbox=dict(boxstyle='round', facecolor='white', alpha=0.8))
    
    plt.tight_layout()
    output_path = OUTPUT_DIR / "1_circumplex_model.png"
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    plt.close()
    
    print(f"Saved: {output_path}")
    print(f"\nQuadrant Distribution:")
    print(f"  Excitement (High V, High A):   {q1:4d} ({q1/total*100:5.1f}%)")
    print(f"  Distress (Low V, High A):      {q2:4d} ({q2/total*100:5.1f}%)")
    print(f"  Depression (Low V, Low A):     {q3:4d} ({q3/total*100:5.1f}%)")
    print(f"  Contentment (High V, Low A):   {q4:4d} ({q4/total*100:5.1f}%)")

def plot_vad_distributions(df):
    """Create distribution plots for VAD dimensions."""
    print("\n" + "="*60)
    print("GENERATING VAD DISTRIBUTIONS PLOT")
    print("="*60)
    
    dimensions = ['valence', 'arousal', 'dominance']
    colors = ['#FF6B6B', '#4ECDC4', '#45B7D1']
    
    fig, axes = plt.subplots(1, 3, figsize=(15, 5))
    
    for ax, dim, color in zip(axes, dimensions, colors):
        # Create histogram
        counts, bins, patches = ax.hist(df[dim], bins=20, color=color, alpha=0.7, 
                                        edgecolor='black', linewidth=1.2)
        
        # Add statistics
        mean_val = df[dim].mean()
        median_val = df[dim].median()
        
        ax.axvline(mean_val, color='red', linestyle='--', linewidth=2, 
                   label=f'Mean: {mean_val:.3f}')
        ax.axvline(median_val, color='blue', linestyle=':', linewidth=2,
                   label=f'Median: {median_val:.3f}')
        
        ax.set_xlabel(dim.capitalize(), fontsize=12, fontweight='bold')
        ax.set_ylabel('Frequency', fontsize=12, fontweight='bold')
        ax.set_title(f'{dim.capitalize()} Distribution\n(n={len(df)})', 
                     fontsize=13, fontweight='bold')
        ax.legend(loc='best', fontsize=10)
        ax.grid(True, alpha=0.3)
        
        # Add statistics text box
        stats_text = f'μ = {df[dim].mean():.3f}\nσ = {df[dim].std():.3f}\nSkew = {stats.skew(df[dim]):.3f}'
        ax.text(0.98, 0.97, stats_text, transform=ax.transAxes,
                verticalalignment='top', horizontalalignment='right',
                fontsize=9, bbox=dict(boxstyle='round', facecolor='white', alpha=0.8))
    
    plt.suptitle('Valence-Arousal-Dominance (VAD) Distributions', 
                 fontsize=16, fontweight='bold', y=1.02)
    plt.tight_layout()
    
    output_path = OUTPUT_DIR / "2_vad_distributions.png"
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    plt.close()
    
    print(f"Saved: {output_path}")

def plot_correlation_matrix(df):
    """Create correlation heatmap for VAD dimensions."""
    print("\n" + "="*60)
    print("GENERATING CORRELATION MATRIX")
    print("="*60)
    
    dimensions = ['valence', 'arousal', 'dominance']
    
    # Calculate correlation matrix
    corr_matrix = df[dimensions].corr()
    
    # Create figure
    fig, ax = plt.subplots(figsize=(10, 8))
    
    # Create heatmap
    mask = np.triu(np.ones_like(corr_matrix, dtype=bool), k=1)
    sns.heatmap(corr_matrix, annot=True, fmt='.4f', cmap='coolwarm', 
                center=0, square=True, linewidths=2, cbar_kws={"shrink": 0.8},
                vmin=-1, vmax=1, mask=mask, ax=ax,
                annot_kws={'fontsize': 14, 'fontweight': 'bold'})
    
    ax.set_title('Correlation Matrix: VAD Dimensions\n(Pearson Correlation)', 
                 fontsize=16, fontweight='bold', pad=20)
    
    # Improve labels
    ax.set_xticklabels([d.capitalize() for d in dimensions], fontsize=12, fontweight='bold')
    ax.set_yticklabels([d.capitalize() for d in dimensions], fontsize=12, fontweight='bold', rotation=0)
    
    # Add p-values as text
    y_pos = 0.5
    for i, dim1 in enumerate(dimensions):
        for j, dim2 in enumerate(dimensions):
            if i < j:
                r, p = stats.pearsonr(df[dim1], df[dim2])
                sig = "***" if p < 0.001 else "**" if p < 0.01 else "*" if p < 0.05 else "ns"
                ax.text(j + 0.5, i + 0.7, f'p={p:.2e}\n{sig}',
                       ha='center', va='center', fontsize=8, style='italic')
    
    plt.tight_layout()
    
    output_path = OUTPUT_DIR / "3_correlation_matrix.png"
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    plt.close()
    
    print(f"Saved: {output_path}")
    print("\nCorrelation Matrix:")
    print(corr_matrix)

def analyze_quadrants(df):
    """Analyze emotional quadrant distributions."""
    print("\n" + "="*60)
    print("EMOTIONAL QUADRANT ANALYSIS")
    print("="*60)
    
    v_mid = df['valence'].mean()
    a_mid = df['arousal'].mean()
    
    # Classify into quadrants
    df['quadrant'] = 'Unknown'
    df.loc[(df['valence'] > v_mid) & (df['arousal'] > a_mid), 'quadrant'] = 'Excitement'
    df.loc[(df['valence'] < v_mid) & (df['arousal'] > a_mid), 'quadrant'] = 'Distress'
    df.loc[(df['valence'] < v_mid) & (df['arousal'] < a_mid), 'quadrant'] = 'Depression'
    df.loc[(df['valence'] > v_mid) & (df['arousal'] < a_mid), 'quadrant'] = 'Contentment'
    
    print("\nQuadrant Statistics:")
    quadrant_counts = df['quadrant'].value_counts()
    for quadrant, count in quadrant_counts.items():
        percentage = (count / len(df)) * 100
        print(f"  {quadrant:15s}: {count:4d} ({percentage:5.1f}%)")
    
    print("\nMean Dominance by Quadrant:")
    for quadrant in ['Excitement', 'Distress', 'Depression', 'Contentment']:
        if quadrant in df['quadrant'].values:
            mean_dom = df[df['quadrant'] == quadrant]['dominance'].mean()
            print(f"  {quadrant:15s}: {mean_dom:.4f}")

def generate_interpretation():
    """Generate interpretation and insights."""
    print("\n" + "="*60)
    print("INTERPRETATION AND INSIGHTS")
    print("="*60)
    
    print("""
The exploratory analysis reveals the following key findings:

1. CIRCUMPLEX MODEL:
   - The circumplex model visualizes the two-dimensional structure of affect
   - Valence (pleasantness) and arousal (activation) form the primary axes
   - Four quadrants represent distinct emotional states:
     * High Valence + High Arousal = Excitement (joy, happiness)
     * Low Valence + High Arousal = Distress (anger, fear)
     * Low Valence + Low Arousal = Depression (sadness, boredom)
     * High Valence + Low Arousal = Contentment (calm, relaxation)

2. VAD DISTRIBUTIONS:
   - All three dimensions show distinct distribution patterns
   - Skewness indicates asymmetry in emotional responses
   - Central tendency measures reveal typical emotional states

3. CORRELATIONS:
   - Correlations between dimensions indicate their relationships
   - Strong correlations suggest dimensional dependence
   - Weak correlations support dimensional independence

4. DOMINANCE:
   - Dominance (sense of control) varies across emotional quadrants
   - Higher dominance typically associated with positive emotions
   - Lower dominance linked to negative emotional states

These findings support the dimensional theory of emotion and provide
a foundation for feature extraction and machine learning classification.
    """)

def main():
    """Main execution function."""
    # Load data
    df = load_data()
    
    # Calculate and display statistics
    calculate_statistics(df)
    calculate_correlations(df)
    
    # Generate plots
    plot_circumplex_model(df)
    plot_vad_distributions(df)
    plot_correlation_matrix(df)
    
    # Additional analysis
    analyze_quadrants(df)
    
    # Generate interpretation
    generate_interpretation()
    
    print("\n" + "="*60)
    print("PHASE 1 COMPLETE")
    print("="*60)
    print(f"\nAll plots saved to: {OUTPUT_DIR}")
    print("Files generated:")
    print("  - 1_circumplex_model.png")
    print("  - 2_vad_distributions.png")
    print("  - 3_correlation_matrix.png")
    print("\nReady to proceed to Phase 2: Signal Preprocessing")
    print("="*60 + "\n")

if __name__ == "__main__":
    main()
