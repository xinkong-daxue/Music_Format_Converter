@echo off
chcp 65001 >nul
echo ============================================
echo   音乐集成工具箱 - 正在启动便携环境...
echo ============================================

:: 1. 启动全能转换器后端 (ncm/kgm)
echo [1/3] 正在启动批量转换引擎...
cd ncm_kgm_kgma_kgg
start /b "" "backend\bin\kugo-converter.exe"
cd ..

:: 2. 启动 QQ 音乐转换助手 (新增部分)
echo [2/3] 正在启动 QQ 音乐转换助手...
:: 使用你的 python_core 运行 bridge.py，/b 表示在后台运行
start /b "" ".\python_core\python.exe" bridge.py

:: 3. 启动网页控制台
echo [3/3] 正在开启控制面板...
start index.html

echo --------------------------------------------
echo 所有后端启动完成！请在网页中查看操作指引。
echo --------------------------------------------