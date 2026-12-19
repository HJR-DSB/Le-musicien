@echo off
setlocal EnableDelayedExpansion
chcp 65001 >nul
cd /d "%~dp0"

set "APP_EXIT="

where node >nul 2>nul
if not errorlevel 1 (
  node "%~dp0local-file-picker-app.js"
  set "APP_EXIT=!ERRORLEVEL!"
) else (
  where py >nul 2>nul
  if not errorlevel 1 (
    py -3 "%~dp0local-file-picker-app.py"
    set "APP_EXIT=!ERRORLEVEL!"
  )
)

if not defined APP_EXIT (
  echo.
  echo 未检测到 Node.js 或 Python 3，无法启动应用。
  echo 请先安装 Node.js 或 Python 3 后再试。
  pause
) else (
  if not "!APP_EXIT!"=="0" (
    echo.
    echo 应用未能持续运行，退出代码：!APP_EXIT!
    echo 请保留此窗口中的错误信息，以便排查。
    pause
  )
)

endlocal