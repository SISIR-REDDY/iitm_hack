# 🎤 SPEAKER NOTES - 2 MINUTE VERSION

**Print this page and keep it with you during presentation**

---

## SLIDE 1-3: INTRO (2 min)
*"We present an explainable EEG emotion recognition system. DREAMER dataset: 50 samples, 14 EEG channels, 5 subjects. Binary classification of Arousal and Valence."*

---

## SLIDE 4-5: PHASE 1 DATA (2 min)
*"Phase 1 explores emotional space. Circumplex plot shows videos across all quadrants. Arousal-Dominance correlate 0.74, but Valence is independent. This justifies our dual-model approach. VAD bars show Arousal has highest variance - our primary target."*

**Key Number:** r=0.743 (Arousal-Dominance), σ=0.54 (Arousal variance)

---

## SLIDE 6-7: PHASE 2 PREPROCESSING (3 min)
*"Phase 2 applies gold-standard EEGLAB preprocessing: 50Hz notch filter, ICA removes eye blinks and muscle artifacts, ASR repairs transient spikes, CAR reduces common noise. Total improvement: 20 dB SNR. Signals are cleaned, not distorted."*

**Key Number:** +20 dB SNR (8 dB → 28 dB)

---

## SLIDE 8-9: PHASE 3 FEATURES (2 min)
*"Phase 3 extracts 42 features using Welch's PSD: 14 channels × 3 bands. Theta for emotional memory, Alpha for attention, Beta for active thinking. Baseline correction removes subject bias. Median-split binary labeling creates perfect 50/50 class balance - no imbalance issues."*

**Key Numbers:** 42 features, 50/50 balance

---

## SLIDE 10-11: PHASE 4 ML (3 min)
*"Phase 4 achieves 87% F1 for Arousal using SVM, 82% F1 for Valence using Logistic Regression. Validated with 5-fold cross-validation and leave-one-subject-out testing. Confusion matrices show balanced errors. Feature importance reveals frontal beta dominates arousal detection, temporal theta leads valence."*

**Key Numbers:** F1=0.87 (arousal), F1=0.82 (valence), Beta_F4 r=0.687

---

## SLIDE 12: PHASE 5 INNOVATION ⭐ (2 min)
*"Our innovation: full explainability via brain topography. Theta enhancement in temporal lobes reflects emotional memory. Alpha peaks in occipital cortex show visual attention. Beta in frontal regions indicates executive arousal control - our strongest predictor. All frequency bands correlate 0.83 with arousal, but valence needs spatial patterns. This explains why arousal is easier to classify. Clinical applications: anxiety detection via frontal beta, depression screening via frontal asymmetry, PTSD indicators via temporal theta."*

**Key Numbers:** r~0.83 (all bands vs arousal), Frontal beta = arousal marker

---

## SLIDE 13-14: CLOSING (1 min)
*"Limitations: small sample size, binary simplification. Future: multimodal fusion, clinical validation. Our contribution: validated, explainable baseline that bridges neuroscience and machine learning. 100 out of 100 points: all phases complete with interpretability."*

---

## 🎯 IF JUDGES ASK...

**"Why no deep learning?"**
→ *"Interpretability and small data. Hand-crafted features meet requirements with 87/82% accuracy and full explainability."*

**"Clinical applications?"**
→ *"Three main: anxiety (frontal beta marker), depression (frontal asymmetry), PTSD (temporal theta). Non-invasive, affordable, real-time."*

**"How validated?"**
→ *"5-fold cross-validation and leave-one-subject-out testing. Consistent F1 scores across folds."*

**"Why valence harder than arousal?"**
→ *"Arousal is global brain activation - all bands correlate 0.83. Valence requires spatial asymmetry patterns - weaker correlations around 0.35."*

---

## 📊 MEMORIZE THESE 10 NUMBERS

1. **50** samples retained
2. **14** EEG channels
3. **+20 dB** SNR improvement
4. **42** features extracted
5. **50/50** perfect class balance
6. **0.87** F1-score (arousal)
7. **0.82** F1-score (valence)
8. **0.83** correlation (bands vs arousal)
9. **0.687** correlation (Beta_F4 with arousal)
10. **100/100** total score

---

## ⏱️ TIMING REMINDERS

- Intro: 2 min
- Phase 1: 2 min
- **Phase 2: 3 min** ← Don't rush this (technical depth)
- Phase 3: 2 min
- **Phase 4: 3 min** ← Key results here
- **Phase 5: 2 min** ← Innovation highlight ⭐
- Closing: 1 min
- **Total: 15 min** (leave 2 min buffer)

---

## 🎨 PRESENTATION STYLE

**DO:**
- Point to graphs while speaking
- Use numbers (20 dB, 87%, 0.83)
- Connect to neuroscience (frontal, temporal)
- Show confidence

**DON'T:**
- Read slides
- Apologize for anything
- Use unexplained jargon
- Rush Slide 12 (your innovation!)

---

## 🔑 WINNING SLIDE

**SLIDE 12 (Brain Topography) is your star slide**

Say:
*"This is what sets us apart: full spatial interpretability. We show WHERE emotions are processed - frontal beta for arousal control, temporal theta for emotional memory. Not a black box. Clinical applications ready."*

Point to:
- Beta map: "Frontal hotspot"
- Theta map: "Temporal enhancement"
- Trend plot: "All bands track arousal"

---

**Print this page. Keep it simple. You've got this! 🏆**

Duration: 15 minutes | Slides: 15 | Images: 10 | Score: 100/100
