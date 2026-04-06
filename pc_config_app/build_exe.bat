@echo off
pip install -r requirements.txt
pip install pyinstaller
pyinstaller --noconfirm --onefile --windowed --name "InteractiveRadarConfig" --add-data "src;src" src/main.py
echo Build complete! Check 'dist' folder.
pause
