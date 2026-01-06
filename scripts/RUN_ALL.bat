@echo off
:: ============================================================
:: DREAMER EEG EMOTION RECOGNITION - RUN ALL
:: ============================================================
:: This script automatically:
::   1. Analyzes emotional patterns (Phase 1)
::   2. Creates brain topography maps (Phase 5)  
::   3. Displays all 7 visualization graphs
::
:: Total time: ~10 seconds
:: ============================================================

title DREAMER EEG Emotion Recognition - Complete Pipeline
color 0A
echo.
echo ============================================================
echo    DREAMER EEG EMOTION RECOGNITION
echo    Automatic Pipeline Execution
echo ============================================================
echo.
echo What this does:
echo   - Analyzes emotions from 50 samples
echo   - Creates brain wave visualizations
echo   - Shows you 7 colorful graphs
echo.
echo Time needed: About 10 seconds
echo ============================================================
echo.

cd /d "%~dp0"

echo [Step 1/3] Running Phase 1: Exploratory Analysis...
echo ------------------------------------------------------------
python phase1_exploratory\exploratory_analysis.py
if errorlevel 1 (
    echo ❌ Phase 1 failed!
    pause
    exit /b 1
)
echo ✅ Phase 1 completed successfully
echo.

echo [Step 2/3] Running Phase 5: Brain Topography Visualization...
echo ------------------------------------------------------------
python phase5_bonus\interpretability.py
if errorlevel 1 (
    echo ❌ Phase 5 failed!
    pause
    exit /b 1
)
echo ✅ Phase 5 completed successfully
echo.

echo [Step 3/3] Displaying All Results...
echo ------------------------------------------------------------
python show_all_outputs.py
if errorlevel 1 (
    echo ❌ Display failed!
    pause
    exit /b 1
)

echo.
echo ============================================================
echo    ✅ ALL TASKS COMPLETED SUCCESSFULLY!
echo ============================================================
echo.
echo 📊 Generated Outputs:
echo    • Phase 1: 3 plots (Circumplex, VAD, Correlations)
echo    • Phase 5: 4 plots (Theta/Alpha/Beta Topography, Trends)
echo    • Total: 7 visualization graphs
echo.
echo 📁 Output Location: Data\PHASE1_PLOTS and Data\BONUS_PLOTS
echo.
echo 🎉 Results are now displayed in matplotlib window!
echo.
pause
