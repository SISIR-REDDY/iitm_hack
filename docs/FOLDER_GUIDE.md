# 📂 DREAMER Project - Folder Structure Guide

## 🎯 Quick Overview

```
DREAMER-EEG-Emotion-Recognition/
│
├── 🚀 START HERE - Main Files
├── 📊 Results & Data  
├── 🔬 Analysis Code
└── ⚙️ Configuration Files
```

---

## 📁 Detailed Structure

### 🚀 START HERE - Main Files

**Files you'll use most:**

| File | What it does | When to use it |
|------|--------------|----------------|
| `RUN_ALL.bat` | Runs everything and shows graphs | **Click this first!** |
| `PROJECT_STATUS.py` | Shows what outputs exist | Check progress |
| `show_all_outputs.py` | Displays all 7 graphs | View results anytime |
| `GETTING_STARTED.txt` | Beginner's guide | **Read this first!** |
| `README.md` | Full documentation | For technical details |

---

### 📊 Results & Data Folder

**Location:** `Data/`

```
Data/
├── RAW_3D_DATASET/
│   └── labels.csv              ← Emotion ratings (50 samples)
│                                  Columns: subject_id, trial_id, 
│                                           valence, arousal, dominance
│
├── PHASE1_PLOTS/               ← Emotion analysis graphs (3 files)
│   ├── 1_circumplex_model.png      → Emotion wheel chart
│   ├── 2_vad_distributions.png     → Rating bar charts  
│   └── 3_correlation_matrix.png    → How emotions relate
│
├── BONUS_PLOTS/                ← Brain topography maps (4 files)
│   ├── topography_theta_band.png   → Memory/focus areas (4-8 Hz)
│   ├── topography_alpha_band.png   → Relaxation areas (8-13 Hz)
│   ├── topography_beta_band.png    → Active thinking (13-30 Hz)
│   └── band_power_trends_analysis.png → Brain wave patterns
│
└── EXTRACTED_FEATURES/         ← Brain wave measurements
    └── band_features.csv           → 42 features per sample
```

**What's in labels.csv:**
- **subject_id**: Person ID (1-5)
- **trial_id**: Video number (1-10)
- **valence**: Happy (high) vs Sad (low) rating
- **arousal**: Excited (high) vs Calm (low) rating  
- **dominance**: In control (high) vs Overwhelmed (low) rating

---

### 🔬 Analysis Code Folders

**Phase 1 - Emotion Analysis** (Beginner-friendly!)
```
phase1_exploratory/
└── exploratory_analysis.py     ← Creates emotion charts
                                   Run time: ~5 seconds
                                   Output: 3 graphs
```

**Phase 5 - Brain Maps** (Cool visualizations!)
```
phase5_bonus/
└── interpretability.py         ← Creates brain topography
                                   Run time: ~3 seconds
                                   Output: 4 brain maps
```

**Phase 3 - Feature Extraction** (Advanced)
```
phase3_features/
└── feature_extraction.py       ← Extracts brain wave features
                                   Needs: Preprocessed EEG data
                                   Output: band_features.csv
```

**Phase 4 - Machine Learning** (Advanced)
```
phase4_ml/
└── affect_recognition.py       ← Trains emotion classifier
                                   Needs: Extracted features
                                   Output: Accuracy metrics
```

**MATLAB Preprocessing** (Expert level)
```
matlab_preprocessing/
├── preprocess_dreamer.m        ← EEG signal cleaning (MATLAB)
└── view_results.py             ← View MATLAB outputs
```

---

### ⚙️ Configuration & Support Files

| File | Purpose | Need to edit? |
|------|---------|---------------|
| `requirements.txt` | Python packages list | No - just install it |
| `run_final_tests.py` | Complete test suite | No - auto runs |
| `load_dreamer.py` | Data loading utility | No - used by scripts |
| `DREAMER.mat` | Raw EEG dataset (432 MB) | No - source data |
| `LICENSE` | MIT License | No - legal info |
| `CITATION.cff` | How to cite this work | No - for papers |

---

## 🎯 Common Tasks

### "I want to see the results!"
```
1. Double-click: RUN_ALL.bat
2. Wait 10 seconds
3. See 7 graphs appear!
```

### "What outputs do I have?"
```
Run: python PROJECT_STATUS.py
```

### "I want to understand the code"
```
Start here: phase1_exploratory/exploratory_analysis.py
- Well commented
- Uses basic Python
- Creates easy-to-understand charts
```

### "Where are my graphs saved?"
```
Emotion graphs: Data/PHASE1_PLOTS/
Brain maps: Data/BONUS_PLOTS/
```

### "I want to analyze my own data"
```
1. Create your labels.csv with columns:
   subject_id, trial_id, valence, arousal, dominance
2. Save to: Data/RAW_3D_DATASET/labels.csv
3. Run: RUN_ALL.bat
```

---

## 📝 File Naming Convention

**Understanding the names:**

- `1_circumplex_model.png` - Number shows order
- `topography_theta_band.png` - Describes content clearly
- `exploratory_analysis.py` - Verb_noun naming
- `RUN_ALL.bat` - CAPS = important main file
- `PROJECT_STATUS.py` - CAPS_WITH_UNDERSCORES

---

## 🎓 Learning Path

**For Beginners:**
1. Read `GETTING_STARTED.txt`
2. Run `RUN_ALL.bat`
3. Look at graphs in `Data/PHASE1_PLOTS/`
4. Check `PROJECT_STATUS.py` to understand structure

**For Intermediate:**
1. Open `phase1_exploratory/exploratory_analysis.py`
2. Read the code comments
3. Try modifying plot colors or titles
4. Run individual phases

**For Advanced:**
1. Explore `phase3_features/` and `phase4_ml/`
2. Implement custom features
3. Try different ML algorithms
4. Use `matlab_preprocessing/` for signal processing

---

## ✅ Quick Checklist

Before running anything, make sure you have:

- [ ] Python installed (3.8 or higher)
- [ ] Required packages: `pip install -r requirements.txt`
- [ ] At least 500 MB free disk space
- [ ] Windows OS (for .bat files) or adapted commands for Mac/Linux

Ready? **Double-click `RUN_ALL.bat` and enjoy!** 🎉

---

## ❓ Need Help?

- **Quick start**: Read `GETTING_STARTED.txt`
- **Technical docs**: Read `README.md`
- **Check outputs**: Run `python PROJECT_STATUS.py`
- **View graphs**: Run `python show_all_outputs.py`

**Happy analyzing!** 🧠✨
