
@echo off
chcp 65001>nul
goto banner
pause 

:banner
cls

echo.
echo                                                                                                  
echo                     █████╗ ███████╗███████╗███████╗███████╗███████╗███████╗ ██████╗██╗   ██╗██████╗ ███████╗
echo                    ██╔══██╗██╔════╝██╔════╝██╔════╝██╔════╝██╔════╝██╔════╝██╔════╝██║   ██║██╔══██╗██╔════╝
echo                    ███████║███████╗███████╗█████╗  ███████╗███████╗█████╗  ██║     ██║   ██║██████╔╝█████╗  
echo                    ██╔══██║╚════██║╚════██║██╔══╝  ╚════██║╚════██║██╔══╝  ██║     ██║   ██║██╔══██╗██╔══╝  
echo                    ██║  ██║███████║███████║███████╗███████║███████║███████╗╚██████╗╚██████╔╝██║  ██║███████╗
echo                    ╚═╝  ╚═╝╚══════╝╚══════╝╚══════╝╚══════╝╚══════╝╚══════╝ ╚═════╝ ╚═════╝ ╚═╝  ╚═╝╚══════╝
echo.
echo. 

echo Select an option:
echo 1. Start Network Diagnostics
echo 2. Show System Information
echo 3. Start File Management
echo 4. Run Disk Cleanup
echo 5. Start Keylogger
echo 6. Run Vulnerability Scanner
echo 7. Exit
set /p choice="Enter your choice (1-7): "

if %choice%==1 goto netdiag
if %choice%==2 goto sysinfo
if %choice%==3 goto filemgmt
if %choice%==4 goto diskclean
if %choice%==5 goto startkeylogger
if %choice%==6 goto startvulnscan
if %choice%==7 exit

goto banner

:netdiag
cls
echo Running Network Diagnostics...
ping 8.8.8.8
ipconfig /all
pause
goto banner

:sysinfo
cls
echo Retrieving System Information...
systeminfo
pause
goto banner

:filemgmt
cls
echo File Management - List Files in Directory
set /p dirpath="Enter the directory path (e.g., C:\Users): "
dir "%dirpath%"
pause
goto banner

:diskclean
cls
echo Running Disk Cleanup...
cleanmgr /sagerun:1
pause
goto banner

:startkeylogger
cls
echo Starting Python Keylogger...
echo ======================================
python files\keyloggerpj.py
echo Keylogger is now running. Press [Esc] in the keylogger window to stop.
pause
goto banner

:startvulnscan
cls
echo Running Vulnerability Scanner...
python files\vuln_scanner.py
pause
goto banner
