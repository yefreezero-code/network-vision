# Network Vision - Deployment Guide

## Quick Start

### On Windows (Recommended for Production)

#### Option 1: Using Python Directly (Fastest)
```batch
# 1. Install dependencies
pip install -r requirements.txt

# 2. Run the application
python main.py

# Or use the launcher
NetworkVision.bat
```

#### Option 2: Build Standalone Executable
**Prerequisites:**
- Python 3.11 or later
- PyInstaller: `pip install pyinstaller`

**Build Steps:**
```powershell
# Open PowerShell and navigate to the repository
cd \path\to\skills-copilot-codespaces-vscode

# Run the build script
.\build.ps1

# Or manually with PyInstaller
pyinstaller main.py --name=NetworkVision --onefile --windowed --hidden-import=PyQt6 --hidden-import=psutil --hidden-import=scapy --hidden-import=pandas --hidden-import=openpyxl --hidden-import=reportlab

# Result: dist\NetworkVision.exe
```

#### Option 3: Create Windows Installer
**Prerequisites:**
- Inno Setup 6.0+ from https://jrsoftware.org/isdl.php

**Steps:**
```powershell
# Build executable first
.\build.ps1

# Open Inno Setup and compile the installer script
# File > Open > install\network_vision.iss > Build
# Result: NetworkVisionSetup.exe
```

---

### On Linux/macOS (Development)

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Run the application
python main.py

# Or use the launcher
chmod +x NetworkVision.sh
./NetworkVision.sh
```

---

## Deployment Methods

### Method 1: Direct Python Execution
**Best for:** Internal teams, cross-platform deployment

1. Install Python 3.11+ on target machines
2. Clone repository or distribute source files
3. Run `pip install -r requirements.txt`
4. Create shortcut to `NetworkVision.bat` (Windows) or `NetworkVision.sh` (Linux)
5. Execute launcher

**Advantages:**
- No compilation needed
- Easy to update source code
- Cross-platform compatible

**Disadvantages:**
- Users need Python installed
- Slower startup (Python startup overhead)

---

### Method 2: Standalone Executable
**Best for:** End users, enterprise deployment

1. Build with PyInstaller: `python build.py` or `.\build.ps1`
2. Distribute `dist\NetworkVision.exe`
3. Users run executable directly
4. No Python installation required

**Advantages:**
- Self-contained
- Fast startup
- Professional appearance

**Disadvantages:**
- Larger file size (~200-300 MB)
- Platform-specific build required

**Windows-specific build:**
```batch
pyinstaller main.py --name=NetworkVision --onefile --windowed ^
  --hidden-import=PyQt6 --hidden-import=psutil --hidden-import=scapy ^
  --hidden-import=pandas --hidden-import=openpyxl --hidden-import=reportlab
```

---

### Method 3: Windows Installer
**Best for:** Enterprise distribution, IT deployment

1. Build executable with PyInstaller
2. Compile Inno Setup script: `install\network_vision.iss`
3. Distribute `NetworkVisionSetup.exe`
4. Users run installer wizard

**Inno Setup Configuration:**
- Automatic Npcap detection and installation
- Start menu shortcuts
- Desktop shortcut option
- Add/Remove Programs entry
- Uninstall support

**Build installer:**
```batch
cd C:\Program Files (x86)\Inno Setup 6
ISCC.exe C:\path\to\network_vision.iss
```

---

## System Requirements

### Minimum Requirements
- **OS:** Windows 10 (64-bit) or Windows 11 (64-bit)
- **RAM:** 512 MB
- **Disk Space:** 300 MB (for executable) or 100 MB (for Python + dependencies)
- **Network:** Local network connectivity
- **Driver:** Npcap (automatically installed by setup)

### Recommended
- **OS:** Windows 11 (64-bit)
- **RAM:** 2 GB
- **Disk Space:** 500 MB (with cache)
- **CPU:** Multi-core processor (for faster scanning)

---

## Post-Installation

### First Run
1. Launch application
2. Application automatically detects network interfaces
3. Gateway detection occurs on startup
4. Configure settings if needed (Settings button)

### Configuration File Location
- Windows: `%USERPROFILE%\.network_vision\config.json`
- Linux: `~/.network_vision/config.json`

### Database Location
- Same directory as executable or source: `network_vision.db`

---

## Troubleshooting Deployment

### Issue: "Python not found" error
**Solution:** Install Python 3.11+ from https://www.python.org/ and add to PATH

### Issue: "ModuleNotFoundError" when running .exe
**Solution:** Re-build with updated hidden-import flags in build.ps1

### Issue: PyInstaller build fails on Linux
**Solution:** PyInstaller requires shared Python libraries. Use Method 1 (Python direct) instead, or build on Windows.

### Issue: Npcap installation fails
**Solution:** Install manually from https://nmap.org/npcap/ or disable in installer

### Issue: GUI doesn't display
**Solution:** Ensure display environment is available. On headless systems, consider using remote desktop.

---

## Distribution Checklist

Before distributing, verify:

- [ ] Executable runs without errors: `.\dist\NetworkVision.exe`
- [ ] All UI elements render correctly (dark mode, dialogs)
- [ ] Network scanning works
- [ ] Database persists device data
- [ ] Export features (CSV, Excel, PDF) work
- [ ] System tray integration functions
- [ ] Settings save and load correctly
- [ ] Installer completes without errors
- [ ] Uninstaller works properly
- [ ] Npcap detection works on target machines

---

## Release Package Contents

```
NetworkVision-0.1.0/
├── NetworkVisionSetup.exe          # Windows installer
├── NetworkVision.exe               # Standalone executable
├── README.md                       # User guide
├── LICENSE                         # Software license
├── docs/
│   ├── USER_MANUAL.md
│   ├── TROUBLESHOOTING.md
│   └── FAQ.md
└── install/
    └── npcap-1.71.exe              # (Optional bundled driver)
```

---

## Automated Deployment (Enterprise)

### Using Group Policy (Windows Domain)
```xml
<!-- Deploy via Software Installation policy -->
<Software-Installation>
    <Package Name="NetworkVision">
        <Source>\\network\share\NetworkVisionSetup.exe</Source>
        <DeploymentOptions>Assigned</DeploymentOptions>
    </Package>
</Software-Installation>
```

### Using Configuration Management Tools
- **SCCM:** Import as application
- **Intune:** Deploy as Win32 app
- **Chocolatey:** Create network-vision package
- **Ansible:** Windows deployment playbook

---

## Version Updates

### Update Check
1. Compare local version with latest release
2. Download new NetworkVisionSetup.exe
3. Run installer (automatically handles upgrade)

### Manual Update
1. Backup existing `network_vision.db` (important!)
2. Uninstall current version
3. Install new version
4. Database is preserved and migrated

---

## Support & Documentation

- **User Guide:** README.md
- **Developer Guide:** DEVELOPMENT.md
- **Implementation Details:** IMPLEMENTATION_SUMMARY.md
- **Issue Tracking:** GitHub Issues
- **Updates:** Check GitHub Releases page

---

## Building for Different Platforms

### Windows x64 (Recommended)
```batch
pyinstaller main.py --name=NetworkVision --onefile --windowed --target-arch x64
```

### Windows x86 (Legacy)
```batch
pyinstaller main.py --name=NetworkVision --onefile --windowed --target-arch x86
```

### Building on Linux/macOS for Windows
Cross-compilation requires Wine or Docker. Recommended: build directly on Windows.

---

**Deployment Status:** Ready for Production ✓
