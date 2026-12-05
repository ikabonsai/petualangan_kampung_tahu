#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
if [ -x ./gradlew ]; then ./gradlew assembleDebug
elif command -v gradle >/dev/null 2>&1; then gradle assembleDebug
else echo 'Gradle belum terpasang. Gunakan Android Studio + Gradle 8.9.' >&2; exit 1; fi
echo 'APK: app/build/outputs/apk/debug/app-debug.apk'
