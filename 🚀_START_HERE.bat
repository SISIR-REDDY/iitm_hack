@echo off
:: ============================================================
:: 🚀 DREAMER - START HERE!
:: ============================================================
:: This is your main entry point to run the entire project.
:: Just double-click this file and everything runs automatically!
:: ============================================================

title DREAMER - Emotion Recognition from Brain Signals
color 0A

echo.
echo ============================================================
echo    🧠 DREAMER EEG EMOTION RECOGNITION
echo ============================================================
echo.
echo    Welcome! This will:
echo      1. Analyze emotional patterns (5 seconds)
echo      2. Create brain maps (3 seconds)
echo      3. Show you 7 colorful graphs
echo.
echo    Total time: ~10 seconds
echo ============================================================
echo.

cd /d "%~dp0"

echo [Step 1/3] Running Phase 1: Emotion Analysis...
echo ------------------------------------------------------------
python phase1_exploratory\exploratory_analysis.py
if errorlevel 1 (
    echo ❌ Phase 1 failed!
    pause
    exit /b 1
)
echo ✅ Phase 1 completed - 3 emotion graphs created!
echo.

echo [Step 2/3] Running Phase 5: Brain Topography...
echo ------------------------------------------------------------
python phase5_bonus\interpretability.py
if errorlevel 1 (
    echo ❌ Phase 5 failed!
    pause
    exit /b 1
)
echo ✅ Phase 5 completed - 4 brain maps created!
echo.

echo [Step 3/3] Displaying All Results...
echo ------------------------------------------------------------
python scripts\show_all_outputs.py
if errorlevel 1 (
    echo ❌ Display failed!
    pause
    exit /b 1
)

echo.
echo ============================================================
echo    ✅ SUCCESS! All 7 graphs are now displayed!
echo ============================================================
echo.
echo 📊 What you see:
echo    • Circumplex Model (emotion wheel)
echo    • VAD Distributions (emotion ratings)
echo    • Correlation Matrix (how emotions relate)
echo    • Theta/Alpha/Beta Brain Maps (brain activity)
echo    • Band Power Trends (brain waves vs emotions)
echo.
echo 📁 Graphs saved to:
echo    • Data\PHASE1_PLOTS\
echo    • Data\BONUS_PLOTS\
echo.
echo 🎉 Enjoy exploring emotional brain patterns!
echo.
pause
