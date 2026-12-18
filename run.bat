@echo off
cd /d "%~dp0"
python -m pip install -r requirements.txt || exit /b 1
python download_models.py || exit /b 1
python -m unittest discover -s tests -v
pause
