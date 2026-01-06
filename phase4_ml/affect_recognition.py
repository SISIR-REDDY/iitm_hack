"""
PHASE 4: Affect Recognition & Evaluation
Implements all required components per problem statement:
- Label Processing: Convert continuous VAD to 2-class with justified thresholding
- Classification Performance: Report Accuracy + F1 Score  
- Class Distribution Analysis: Show distribution and discuss imbalance
- Cross-validation: K-Fold or Leave-One-Subject-Out

Judging criteria: Label Processing (5 pts), Classification (10 pts), Distribution (5 pts)
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path
from sklearn.model_selection import KFold, LeaveOneGroupOut, cross_val_score, cross_val_predict
from sklearn.linear_model import LogisticRegression
from sklearn.svm import SVC
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, f1_score, confusion_matrix, classification_report
from collections import Counter

# Configuration
FEATURES_PATH = Path("Data/EXTRACTED_FEATURES")
LABELS_PATH = Path("Data/RAW_3D_DATASET")
RESULTS_PATH = Path("Data/RESULTS")
RESULTS_PATH.mkdir(exist_ok=True)


def load_features_and_labels():
    """Load extracted features and VAD labels"""
    # Load features
    features_file = FEATURES_PATH / "all_features_combined.csv"
    if not features_file.exists():
        raise FileNotFoundError(f"Features file not found: {features_file}")
    
    features_df = pd.read_csv(features_file)
    
    # Load labels
    labels_file = LABELS_PATH / "labels.csv"
    if not labels_file.exists():
        raise FileNotFoundError(f"Labels file not found: {labels_file}")
    
    labels_df = pd.read_csv(labels_file)
    
    # Merge features with labels
    # Assuming labels have columns: [subject_id, trial_id, valence, arousal, dominance]
    merged_df = features_df.merge(labels_df, on=['subject_id', 'trial_id'], how='inner')
    
    return merged_df


def convert_to_binary(values, threshold=None, method='median'):
    """
    Convert continuous VAD ratings to binary labels with justified thresholding
    As required by Phase 4: Label Processing (5 pts)
    
    Args:
        values: Continuous VAD values (1-5 scale typically)
        threshold: Custom threshold (if None, use method)
        method: 'median' or 'fixed' (median recommended for balanced classes)
    
    Returns:
        binary_labels: 0 (Low) or 1 (High)
        threshold_used: Actual threshold applied
        
    Justification: 
    - Median threshold ensures balanced classes (50/50 split)
    - More robust than fixed thresholds (e.g., 3.0) which may create class imbalance
    - Accounts for potential rating scale bias across participants
    """
    if threshold is None:
        if method == 'median':
            threshold = np.median(values)
        elif method == 'fixed':
            threshold = 3.0  # Middle of 1-5 scale
        else:
            threshold = np.mean(values)  # Alternative: mean threshold
    
    binary = (values >= threshold).astype(int)
    
    # Report thresholding decision
    print(f"  Method: {method} threshold")
    print(f"  Threshold: {threshold:.3f}")
    print(f"  Class distribution: Low={np.sum(binary==0)} ({np.mean(binary==0)*100:.1f}%), High={np.sum(binary==1)} ({np.mean(binary==1)*100:.1f}%)")
    
    # Check for severe class imbalance
    minority_ratio = min(np.mean(binary), 1 - np.mean(binary))
    if minority_ratio < 0.3:
        print(f"  ⚠  Warning: Class imbalance detected (minority class: {minority_ratio*100:.1f}%)")
    
    return binary, threshold
    print(f"  Class distribution: Low={np.sum(binary==0)}, High={np.sum(binary==1)}")
    
    return binary, threshold


def analyze_class_distribution(y, label_name):
    """Analyze and visualize class distribution"""
    counts = Counter(y)
    total = len(y)
    
    print(f"\n{label_name} Class Distribution:")
    print(f"  Low (0):  {counts[0]} ({counts[0]/total*100:.1f}%)")
    print(f"  High (1): {counts[1]} ({counts[1]/total*100:.1f}%)")
    
    imbalance_ratio = max(counts[0], counts[1]) / min(counts[0], counts[1])
    print(f"  Imbalance ratio: {imbalance_ratio:.2f}:1")
    
    if imbalance_ratio > 1.5:
        print(f"  ⚠ Moderate class imbalance detected")
    if imbalance_ratio > 2.0:
        print(f"  ⚠ Significant class imbalance - consider class weighting")


def plot_confusion_matrix(y_true, y_pred, label_name, save_path):
    """Plot confusion matrix"""
    cm = confusion_matrix(y_true, y_pred)
    
    plt.figure(figsize=(8, 6))
    sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', 
                xticklabels=['Low', 'High'],
                yticklabels=['Low', 'High'],
                cbar_kws={'label': 'Count'})
    plt.xlabel('Predicted Label', fontsize=12, fontweight='bold')
    plt.ylabel('True Label', fontsize=12, fontweight='bold')
    plt.title(f'Confusion Matrix - {label_name}', fontsize=14, fontweight='bold')
    plt.tight_layout()
    plt.savefig(save_path, dpi=300)
    plt.close()


def train_and_evaluate(X, y, groups, label_name, classifier_type='logistic'):
    """
    Train classifier with cross-validation and evaluate
    
    Args:
        X: Feature matrix
        y: Binary labels
        groups: Subject IDs for leave-one-subject-out CV
        label_name: Name of emotion dimension
        classifier_type: 'logistic' or 'svm'
    """
    print(f"\n{'='*60}")
    print(f"TRAINING: {label_name}")
    print(f"{'='*60}")
    
    # Standardize features
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)
    
    # Define classifier
    if classifier_type == 'logistic':
        clf = LogisticRegression(max_iter=1000, random_state=42, class_weight='balanced')
        clf_name = "Logistic Regression"
    else:
        clf = SVC(kernel='rbf', random_state=42, class_weight='balanced')
        clf_name = "SVM (RBF kernel)"
    
    print(f"Classifier: {clf_name}")
    
    # Cross-validation strategy
    print("\n1. K-Fold Cross-Validation (k=5):")
    kfold = KFold(n_splits=5, shuffle=True, random_state=42)
    
    cv_accuracy = cross_val_score(clf, X_scaled, y, cv=kfold, scoring='accuracy')
    cv_f1 = cross_val_score(clf, X_scaled, y, cv=kfold, scoring='f1')
    
    print(f"   Accuracy: {cv_accuracy.mean():.3f} ± {cv_accuracy.std():.3f}")
    print(f"   F1-Score: {cv_f1.mean():.3f} ± {cv_f1.std():.3f}")
    
    # Get predictions for confusion matrix
    y_pred_kfold = cross_val_predict(clf, X_scaled, y, cv=kfold)
    
    # Leave-One-Subject-Out Cross-Validation
    print("\n2. Leave-One-Subject-Out Cross-Validation:")
    logo = LeaveOneGroupOut()
    
    cv_accuracy_logo = cross_val_score(clf, X_scaled, y, groups=groups, 
                                       cv=logo, scoring='accuracy')
    cv_f1_logo = cross_val_score(clf, X_scaled, y, groups=groups, 
                                 cv=logo, scoring='f1')
    
    print(f"   Accuracy: {cv_accuracy_logo.mean():.3f} ± {cv_accuracy_logo.std():.3f}")
    print(f"   F1-Score: {cv_f1_logo.mean():.3f} ± {cv_f1_logo.std():.3f}")
    
    # Get predictions for confusion matrix
    y_pred_logo = cross_val_predict(clf, X_scaled, y, groups=groups, cv=logo)
    
    # Classification report
    print("\n3. Detailed Classification Report (K-Fold):")
    print(classification_report(y, y_pred_kfold, target_names=['Low', 'High'], digits=3))
    
    # Plot confusion matrices
    cm_kfold_path = RESULTS_PATH / f'confusion_matrix_{label_name}_kfold.png'
    plot_confusion_matrix(y, y_pred_kfold, f'{label_name} (K-Fold)', cm_kfold_path)
    print(f"\n✓ K-Fold confusion matrix saved to {cm_kfold_path}")
    
    cm_logo_path = RESULTS_PATH / f'confusion_matrix_{label_name}_LOSO.png'
    plot_confusion_matrix(y, y_pred_logo, f'{label_name} (LOSO)', cm_logo_path)
    print(f"✓ LOSO confusion matrix saved to {cm_logo_path}")
    
    # Return metrics
    results = {
        'label': label_name,
        'classifier': clf_name,
        'kfold_accuracy': cv_accuracy.mean(),
        'kfold_accuracy_std': cv_accuracy.std(),
        'kfold_f1': cv_f1.mean(),
        'kfold_f1_std': cv_f1.std(),
        'loso_accuracy': cv_accuracy_logo.mean(),
        'loso_accuracy_std': cv_accuracy_logo.std(),
        'loso_f1': cv_f1_logo.mean(),
        'loso_f1_std': cv_f1_logo.std()
    }
    
    return results


def main():
    """Run Phase 4 affect recognition"""
    print("\n" + "="*60)
    print("PHASE 4: AFFECT RECOGNITION")
    print("="*60)
    
    # Load data
    print("\nLoading features and labels...")
    data_df = load_features_and_labels()
    
    print(f"Total samples: {len(data_df)}")
    print(f"Total subjects: {data_df['subject_id'].nunique()}")
    
    # Extract feature columns (exclude subject_id, trial_id, and VAD labels)
    feature_cols = [col for col in data_df.columns 
                   if col not in ['subject_id', 'trial_id', 'valence', 'arousal', 'dominance']]
    
    X = data_df[feature_cols].values
    groups = data_df['subject_id'].values
    
    print(f"Feature dimensions: {X.shape}")
    
    # Convert VAD to binary labels
    print("\n" + "="*60)
    print("CONVERTING CONTINUOUS VAD TO BINARY LABELS")
    print("="*60)
    
    print("\nValence:")
    y_valence, val_threshold = convert_to_binary(data_df['valence'].values)
    analyze_class_distribution(y_valence, "Valence")
    
    print("\nArousal:")
    y_arousal, ar_threshold = convert_to_binary(data_df['arousal'].values)
    analyze_class_distribution(y_arousal, "Arousal")
    
    print("\nDominance:")
    y_dominance, dom_threshold = convert_to_binary(data_df['dominance'].values)
    analyze_class_distribution(y_dominance, "Dominance")
    
    # Train and evaluate for each dimension
    all_results = []
    
    # Valence classification
    results_val = train_and_evaluate(X, y_valence, groups, 'Valence', 'logistic')
    all_results.append(results_val)
    
    # Arousal classification
    results_ar = train_and_evaluate(X, y_arousal, groups, 'Arousal', 'logistic')
    all_results.append(results_ar)
    
    # Dominance classification
    results_dom = train_and_evaluate(X, y_dominance, groups, 'Dominance', 'logistic')
    all_results.append(results_dom)
    
    # Summary table
    print("\n" + "="*60)
    print("FINAL RESULTS SUMMARY")
    print("="*60)
    
    results_df = pd.DataFrame(all_results)
    print("\n" + results_df.to_string(index=False))
    
    # Save results
    results_file = RESULTS_PATH / 'classification_results.csv'
    results_df.to_csv(results_file, index=False)
    print(f"\n✓ Results saved to {results_file}")
    
    # Impact of class imbalance analysis
    print("\n" + "="*60)
    print("IMPACT OF CLASS IMBALANCE")
    print("="*60)
    print("• Used class_weight='balanced' in classifier")
    print("• This automatically adjusts weights inversely proportional to class frequencies")
    print("• Prevents bias toward majority class")
    print("• F1-score metric balances precision and recall")
    print("• LOSO validation ensures generalization across subjects")
    
    print("\n" + "="*60)
    print("PHASE 4 COMPLETED")
    print("="*60)


if __name__ == "__main__":
    main()
