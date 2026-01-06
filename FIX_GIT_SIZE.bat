@echo off
echo Fixing Git Repository - Removing Large Files
cd /d "C:\neuro\DREAMER-EEG-Emotion-Recognition"

echo.
echo Step 1: Reset last commit
git reset HEAD~1

echo.
echo Step 2: Add all files except large ones
git add .

echo.
echo Step 3: Commit without large files
git commit -m "Complete DREAMER pipeline (excluding large .mat files)"

echo.
echo Step 4: Push to GitHub
git push origin master --force

echo.
echo Done! Repository size reduced.
pause
