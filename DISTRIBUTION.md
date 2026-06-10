# Network Vision Distribution Package

**Version:** 0.1.0  
**Release Date:** June 10, 2026  
**Target Platforms:** Windows 10/11 (64-bit)

---

## Distribution Methods

### 1. **NetworkVisionSetup.exe** (Recommended)
Professional Windows installer with:
- ✓ Automatic dependency installation
- ✓ Npcap driver detection and installation
- ✓ Start menu shortcuts
- ✓ Uninstall support
- ✓ Add/Remove Programs entry

**Size:** ~250-350 MB  
**Installation Time:** 2-3 minutes

**To create:**
```batch
# On Windows with PyInstaller and Inno Setup installed
.\build.ps1 -BuildInstaller
```

---

### 2. **NetworkVision.exe** (Standalone)
Self-contained executable, no installation required:
- ✓ Single-file bundle
- ✓ Direct execution
- ✓ Zero dependencies (except Npcap driver)

**Size:** ~200-300 MB  
**Setup Time:** None (instant launch)

**To create:**
```batch
.\build.ps1
```

---

### 3. **Python Distribution** (Development/Portable)
Source code with Python launcher scripts:
- ✓ Cross-platform (Windows/Linux/macOS)
- ✓ Easy to customize
- ✓ Requires Python 3.11+

**Size:** ~5-10 MB (without .git)

**Usage:**
```batch
pip install -r requirements.txt
python main.py
```

---

## Quick Deployment Guide

### For End Users
1. Download `NetworkVisionSetup.exe`
2. Double-click to run installer
3. Follow on-screen prompts
4. Click "Launch Network Vision" at end
5. Select network interface and start scanning

### For IT Administrators
1. Download `NetworkVisionSetup.exe` or `NetworkVision.exe`
2. Deploy via:
   - Group Policy (GPO)
   - Microsoft Intune
   - SCCM
   - Manual distribution
3. Configure `~\.network_vision\config.json` for organization defaults
4. Distribute Npcap separately if needed

### For Developers
1. Clone repository
2. Install Python 3.11+
3. Run: `pip install -r requirements.txt`
4. Execute: `python main.py`

---

## Files in This Distribution

```
NetworkVision-Release/
├── NetworkVisionSetup.exe              # Professional installer
├── NetworkVision.exe                   # Standalone executable
├── README.md                           # User guide
├── DEPLOYMENT.md                       # Deployment instructions
├── LICENSE                             # MIT License
├── docs/
│   ├── USER_MANUAL.md                  # Complete user guide
│   ├── FAQ.md                          # Frequently asked questions
│   └── TROUBLESHOOTING.md              # Troubleshooting guide
└── portable/
    └── NetworkVision-portable.zip      # Python-based portable version
```

---

## Minimum System Requirements

| Component | Requirement |
|-----------|-------------|
| OS | Windows 10 (build 1909+) or Windows 11 |
| Architecture | 64-bit |
| RAM | 512 MB minimum, 2 GB recommended |
| Disk Space | 300 MB for installer version |
| Network | Local LAN connectivity |
| Driver | Npcap (auto-installed) |

---

## Features in This Release

✅ **Network Discovery**
- Multi-threaded LAN scanning (16 threads default)
- ICMP-based host detection
- ARP MAC address resolution
- Automatic gateway detection

✅ **Device Management**
- Real-time device table
- Automatic classification (8+ device types)
- Device history tracking
- Uptime calculation

✅ **Specialized Detection**
- IP camera discovery (ONVIF/RTSP)
- DVR/NVR system identification
- Service port scanning
- Vendor OUI resolution

✅ **User Interface**
- Professional PyQt6 dashboard
- Dark mode support
- Bilingual UI (English/Arabic)
- Interactive network topology map
- System tray integration

✅ **Data Management**
- SQLite local database
- Event logging
- CSV/Excel/PDF export
- Scheduled reporting (framework ready)

✅ **System Integration**
- Windows service ready (custom wrapper needed)
- Registry integration
- Shortcut creation
- Auto-start option

---

## Installation Verification Checklist

After installation, verify:

- [ ] Application launches without errors
- [ ] Network interface appears in dropdown
- [ ] Gateway is correctly identified
- [ ] "Start Scan" button initiates scanning
- [ ] Devices appear in the table within 30 seconds
- [ ] Dark mode toggle works
- [ ] Language selector functions
- [ ] System tray minimize works
- [ ] Settings dialog opens and saves
- [ ] Export functions create files
- [ ] Database file exists (`network_vision.db` or `%APPDATA%`)

---

## Support Information

**Issue Tracker:** https://github.com/yefreezero-code/skills-copilot-codespaces-vscode/issues  
**Documentation:** See included DEPLOYMENT.md and README.md  
**License:** MIT License (see LICENSE file)

---

## Version History

**0.1.0 (Current) - June 10, 2026**
- Initial release
- Core network discovery engine
- PyQt6 UI with dashboard
- CSV/Excel/PDF export
- System tray integration
- Bilingual support (EN/AR)

---

**Status:** ✓ Ready for Production Deployment

For deployment assistance, refer to [DEPLOYMENT.md](DEPLOYMENT.md)
