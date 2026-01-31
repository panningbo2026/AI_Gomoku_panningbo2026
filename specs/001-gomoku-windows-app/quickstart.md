# quickstart.md

## Overview

This project will produce a runnable Gomoku desktop application for 64-bit Windows (x86_64). The initial prototype uses Python 3.11 with `tkinter` for UI and a simple AI engine. Packaging is done with `PyInstaller` to create a distributable executable.

## Prerequisites (developer machine)

- Windows x86_64 for building/testing (or Windows subsystem/VM)
- Python 3.11 installed and added to PATH
- Optional: virtualenv
- PyInstaller (for building executable)

## Run locally (quick)

1. Create and activate a virtual environment (recommended):

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python src/main.py
```

2. App will open a window with the Gomoku board. Choose "Play vs Computer" to start.

## Build a distributable (x86_64 exe)

1. Install PyInstaller:

```bash
pip install pyinstaller
```

2. Create a single-folder build (recommended for easier troubleshooting):

```bash
pyinstaller --noconfirm --onedir --windowed --name Gomoku64 src/main.py
```

3. The distributable will be in `dist/Gomoku64/` — distribute that folder or create an installer.

## Notes

- Use permissive-licensed third-party code only. Record any external sources in `THIRD_PARTY.md` before distribution.
- If single-file build is required (`--onefile`), test thoroughly for antivirus/loader issues.
