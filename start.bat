@echo off
chcp 65001 >nul
echo ========================================
echo    企项一体化管控平台 - 启动服务
echo ========================================
echo.

:: 检查Python是否安装
python --version >nul 2>&1
if errorlevel 1 (
    echo [错误] 未检测到Python，请安装Python 3.x
    pause
    exit /b 1
)

echo [信息] Python版本:
python --version
echo.

:: 启动HTTP服务器
echo [信息] 正在启动服务...
echo [信息] 访问地址: http://localhost:8080
echo [信息] 按 Ctrl+C 停止服务
echo.

cd /d "%~dp0"
python -m http.server 8080

pause
