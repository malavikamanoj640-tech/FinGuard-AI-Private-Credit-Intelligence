@echo off
setlocal
cd /d "%~dp0"
if not exist venv\Scripts\python.exe (
  echo Create the virtual environment first:
  echo py -3.13 -m venv venv
  echo venv\Scripts\activate
  echo pip install -r requirements.txt
  pause
  exit /b 1
)
call venv\Scripts\activate
python app.py
pause
