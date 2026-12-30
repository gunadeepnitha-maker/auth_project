@echo off
cd /d "%~dp0"
set PY=py
where py >nul 2>nul || set PY=python
if not exist venv\Scripts\python.exe %PY% -m venv venv
if not exist venv\Scripts\python.exe goto nopython
venv\Scripts\python.exe -m pip install -r requirements.txt || goto failed
venv\Scripts\python.exe setup_db.py || goto failed
venv\Scripts\python.exe manage.py migrate || goto failed
venv\Scripts\python.exe manage.py seed_showroom || goto failed
echo.
echo Open Guna Cars in your browser: http://127.0.0.1:8000/
echo Login / Register: http://127.0.0.1:8000/login/  ^|  http://127.0.0.1:8000/register/
echo Keep this window open. Press Ctrl+C to stop.
venv\Scripts\python.exe manage.py runserver
pause
exit /b
:nopython
echo Python not found. Install Python from python.org and tick "Add python.exe to PATH".
:failed
echo.
echo Something failed. Take a screenshot of this window and send it.
pause
