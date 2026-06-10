# Network Vision Development Guide

## Project Structure

```
network_vision/
├── src/network_vision/
│   ├── __init__.py              # Package entry point
│   ├── __main__.py              # Module entry point
│   ├── app.py                   # Application bootstrap
│   ├── config/                  # Configuration management
│   │   ├── __init__.py
│   │   └── config.py            # Config file handling
│   ├── db/                      # Database layer
│   │   ├── __init__.py
│   │   └── database.py          # SQLite wrapper
│   ├── network/                 # Network operations
│   │   ├── __init__.py
│   │   ├── discovery.py         # Basic network discovery
│   │   ├── subnet_scanner.py    # Subnet scanning with threading
│   │   ├── monitor.py           # Background monitor thread
│   │   ├── classification.py    # Device type classification
│   │   └── camera_detection.py  # Camera/DVR detection
│   ├── reporting/               # Export and reporting
│   │   ├── __init__.py
│   │   └── exporter.py          # CSV/Excel/PDF exports
│   ├── resources/               # UI resources
│   │   ├── translations.py      # Bilingual text (EN/AR)
│   │   └── icons/               # (future) Icon assets
│   └── ui/                      # User interface
│       ├── __init__.py
│       ├── main_window.py       # Main application window
│       ├── topology_canvas.py   # Interactive network topology
│       ├── settings_dialog.py   # Settings configuration UI
│       ├── device_dashboards.py # Camera/DVR specialized views
│       ├── event_log.py         # Network event logger
│       └── topology_map.py      # (legacy placeholder)
├── install/                     # Installation files
│   ├── network_vision.iss       # Inno Setup script
│   ├── npcap_check.ps1          # Npcap detection script
│   └── icon.ico                 # (future) Application icon
├── main.py                      # Entry point
├── build.py                     # PyInstaller build script
├── requirements.txt             # Python dependencies
├── pyproject.toml               # Package metadata
└── README.md                    # User documentation
```

## Module Reference

### Core Backend

**database.py**
- SQLite schema for devices, events, interfaces
- CRUD operations for device records
- Event logging functionality

**discovery.py**
- Network interface enumeration
- Gateway detection (Windows/Unix)
- Hostname resolution and ping testing

**subnet_scanner.py**
- Multi-threaded host scanning (default 10 threads)
- ARP table reading
- Concurrent ping/hostname lookup

**monitor.py (NetworkMonitor)**
- Periodic background scanning
- PyQt6 signals for real-time UI updates
- Interface selection and gateway management

**classification.py**
- Device type classification heuristics
- Service detection from port mappings
- Keywords for camera, DVR, printer, mobile, etc.

**camera_detection.py**
- ONVIF protocol detection
- RTSP port scanning
- Common camera/DVR port service mapping

### Configuration & Reporting

**config.py (ConfigManager)**
- JSON-based configuration storage
- Default settings (scan interval, threads, language, dark mode)
- Save/load user preferences

**exporter.py (ReportExporter)**
- CSV export (ISO format)
- Excel export with pandas
- PDF generation with reportlab

### User Interface

**main_window.py (MainWindow)**
- Dashboard with device statistics
- Device table with real-time updates
- System tray integration
- Language toggle (English/Arabic)
- Dark mode support
- Device discovery signals

**topology_canvas.py**
- Interactive network graph visualization
- Router-centered node layout
- Color-coded device types
- Pan/zoom/drag interactions
- Device node rendering with device type icons

**settings_dialog.py (SettingsDialog)**
- Scan interval configuration
- Thread count adjustment
- Language and theme selection
- Notification preferences

**device_dashboards.py**
- CameraDashboard: IP camera list with ONVIF/RTSP status
- DVRDashboard: DVR/NVR system overview

**event_log.py (EventLogViewer)**
- Real-time event display
- Search/filter functionality
- Event type and timestamp logging

## Building for Windows

### Prerequisites
1. Python 3.11+
2. All dependencies installed: `pip install -r requirements.txt`
3. Inno Setup (for installer creation)

### Build Steps

1. **Create executable:**
   ```bash
   python build.py
   ```
   This generates `dist/NetworkVision.exe`

2. **Create installer:**
   - Open `install/network_vision.iss` in Inno Setup
   - Compile to generate `NetworkVisionSetup.exe`
   - Installer automatically checks for Npcap

### Running Locally

```bash
# Direct execution
python main.py

# Or via module
python -m src.network_vision.app
```

## Key Features Implemented

✓ **Network Discovery**
- Multi-threaded LAN scanning
- ARP resolution
- ICMP ping with latency measurement

✓ **Device Classification**
- Automatic type detection (camera, DVR, printer, mobile, etc.)
- Service-based heuristics

✓ **Specialized Modules**
- IP camera detection (ONVIF/RTSP)
- DVR/NVR port scanning
- Service enumeration

✓ **User Interface**
- Real-time device table
- Interactive topology map
- Statistics dashboard
- Event log with search

✓ **Bilingual Support**
- English and Arabic
- RTL layout-ready (partial in current build)
- Language toggle at runtime

✓ **Data Persistence**
- SQLite database
- Device history tracking
- Event logging

✓ **Reporting**
- CSV export
- Excel export
- PDF reports

✓ **System Integration**
- System tray minimize
- Background monitoring
- Dark mode support

## Next Steps for Full Release

1. **Icon and Branding**
   - Add application icon `install/icon.ico`
   - Update installer branding

2. **RTL Support Enhancement**
   - Implement full right-to-left layout for Arabic UI
   - Bidirectional text handling

3. **Npcap Integration**
   - Test Npcap detection logic in PowerShell
   - Verify installer bundling

4. **Testing & Optimization**
   - Load testing with large networks (1000+ devices)
   - Memory/CPU profiling for background scanning
   - UI responsiveness optimization

5. **Advanced Features**
   - Network map image export
   - Scheduled report generation
   - Device alert rules and notifications
   - Multi-interface dashboard tabs

6. **Deployment**
   - Code signing for Windows
   - Installer digital signature
   - Auto-update mechanism (optional)

## Troubleshooting

**ImportError: No module named 'PyQt6'**
```bash
pip install -r requirements.txt
```

**Network scanning returns no devices**
- Verify gateway detection: Check `detect_default_gateway()`
- Test ping functionality: Ensure ICMP is enabled
- Check firewall rules

**Topology map not rendering**
- Verify gateway node added with `add_gateway_node()`
- Check device node positions calculated correctly
- Ensure QGraphicsScene rendering initialized

## Development Notes

- All network operations use standard library + psutil/scapy
- **No exploits or attack vectors** - strictly monitoring/discovery
- Thread-safe database operations with row factory
- PyQt6 signals connect background threads to UI safely
- Configuration persisted to user home directory
