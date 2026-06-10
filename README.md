# Network Vision

Network Vision is a Windows-focused desktop application prototype for local network discovery, monitoring, asset classification, and interactive topology visualization.

## Project scope
- Python 3.11+ application with PyQt6 user interface
- Local SQLite database storage
- Network adapter selection, gateway detection, and device monitoring
- Bilingual UI support with RTL-ready Arabic layout
- Standalone packaging via PyInstaller and Windows installer via Inno Setup

## Getting started
1. Create and activate a Python 3.11 virtual environment.
2. Install dependencies:
   ```bash
   python -m pip install -r requirements.txt
   ```
3. Run the app:
   ```bash
   python -m src.network_vision.app
   ```

## Notes
This repository currently contains the initial implementation skeleton and installer scaffolding for the Network Vision project.
