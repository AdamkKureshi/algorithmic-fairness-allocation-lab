@echo off
cd /d "%~dp0"
python -m streamlit run app.py --server.address 127.0.0.1 --server.headless false
if errorlevel 1 pause
