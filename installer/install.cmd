@echo off
rem Runs after the self-extracting installer unpacks its payload.
setlocal
set "SRC=%~dp0"
set "DEST=%LOCALAPPDATA%\Programs\CETForTheTele"
echo.
echo   CET Glass Lab - TeleAgent edition
echo   Installing to %DEST%
echo.
if not exist "%DEST%" mkdir "%DEST%"
copy /Y "%SRC%CET-Glass-Lab.exe" "%DEST%\CET-Glass-Lab.exe" >nul || goto :failed
if exist "%SRC%app.ico" copy /Y "%SRC%app.ico" "%DEST%\app.ico" >nul
powershell -NoProfile -ExecutionPolicy Bypass -File "%SRC%install.ps1" -Dest "%DEST%" || goto :failed
echo   Done. Starting CET Glass Lab...
start "" "%DEST%\CET-Glass-Lab.exe"
exit /b 0

:failed
echo.
echo   Installation failed. Nothing was installed.
pause
exit /b 1
