#!/usr/bin/env bash
# Build script for Windows distributable using PyInstaller
set -euo pipefail

APP_NAME=Gomoku64
ENTRY=src/main.py

echo "Creating build (onedir) for ${APP_NAME}..."
pyinstaller --noconfirm --onedir --windowed --name "${APP_NAME}" "${ENTRY}"

echo "Build finished. See dist/${APP_NAME}/"
