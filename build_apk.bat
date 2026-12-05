@echo off
cd /d "%~dp0"
if exist gradlew.bat (call gradlew.bat assembleDebug) else (gradle assembleDebug)
if errorlevel 1 (echo Build gagal: periksa Gradle, Android SDK, dan Java 17 & exit /b 1)
echo app\build\outputs\apk\debug\app-debug.apk
