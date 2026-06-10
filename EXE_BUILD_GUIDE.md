# Windows EXE Build Instructions

## Quick Summary
This project can be deployed as a standalone Windows executable (.exe) without requiring Python to be installed on user machines.

---

## Steps to Build Your .exe File (On Windows)

### Prerequisites
1. **Windows 10 or 11** (64-bit)
2. **Python 3.11 or later** - Download from https://www.python.org/
   - Check "Add Python to PATH" during installation
3. **PyInstaller** - Will be installed automatically

### Build Your Executable

#### Option A: Using PowerShell (Easiest)
```powershell
# 1. Open PowerShell
# 2. Navigate to the repository
cd C:\path\to\skills-copilot-codespaces-vscode

# 3. Run the build script
.\build.ps1

# Result: NetworkVision.exe in the dist\ folder
```

#### Option B: Using Command Prompt
```batch
REM 1. Open Command Prompt
REM 2. Navigate to the repository
cd C:\path\to\skills-copilot-codespaces-vscode

REM 3. Install PyInstaller
pip install pyinstaller

REM 4. Build the executable
pyinstaller main.py --name=NetworkVision --onefile --windowed ^
  --hidden-import=PyQt6 --hidden-import=psutil --hidden-import=scapy ^
  --hidden-import=pandas --hidden-import=openpyxl --hidden-import=reportlab

REM Result: NetworkVision.exe in the dist\ folder
```

#### Option C: Using Python Directly
```batch
python build.py
```

---

## What You Get

✓ **dist\NetworkVision.exe** (~250-300 MB)
- Single standalone executable file
- No Python installation required on target machine
- Just double-click to run

---

## How to Distribute

### For Individual Users
1. Send them the `NetworkVision.exe` file
2. They double-click to run it
3. Done!

### For Enterprise Deployment
1. Create installer with Inno Setup (optional):
   - Install Inno Setup from https://jrsoftware.org/isdl.php
   - Open `install\network_vision.iss`
   - Click "Compile"
   - Result: `NetworkVisionSetup.exe`

2. Or distribute the .exe directly

---

## System Requirements for End Users

- **Windows 10 or 11** (64-bit)
- **512 MB RAM minimum** (2 GB recommended)
- **300 MB disk space**
- **Network adapter** (Wi-Fi or Ethernet)
- **Npcap driver** (auto-installed on first run or during setup)

---

## First Run

1. User downloads and runs `NetworkVision.exe`
2. Application auto-detects network interfaces
3. Scans LAN for connected devices
4. Displays in real-time dashboard

---

## Troubleshooting

### "Application failed to initialize"
- Ensure Visual C++ Runtime is installed
- Download from: https://support.microsoft.com/en-us/help/2977003

### "Missing DLL" errors
- Run the build script again: `.\build.ps1`
- Rebuild the executable with latest PyInstaller

### Npcap not installing
- Install manually: https://nmap.org/npcap/
- Or use Python launcher (`NetworkVision.bat`) instead

---

## What's Included in the .exe

The executable bundle contains:
- Python runtime (embedded)
- PyQt6 GUI framework
- Network scanning libraries (psutil, scapy, nmap)
- Database engine (SQLite)
- Export libraries (pandas, reportlab)
- All application code

**Total Size:** 250-300 MB

---

## Next Steps

1. **Build:** Run `.\build.ps1` on Windows
2. **Test:** Double-click `dist\NetworkVision.exe`
3. **Deploy:** Send the .exe to users or create installer
4. **Distribute:** Users run it immediately, no setup needed

---

## Helpful Links

- Python Download: https://www.python.org/downloads/
- Inno Setup: https://jrsoftware.org/isdl.php
- Npcap Driver: https://nmap.org/npcap/
- PyInstaller Docs: https://pyinstaller.org/

---

**Status:** Your application is ready to be built into an .exe! 🎉
