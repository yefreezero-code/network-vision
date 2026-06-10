from pathlib import Path
from typing import Optional

from PyQt6.QtCore import Qt, QSize
from PyQt6.QtGui import QAction, QIcon
from PyQt6.QtWidgets import (
    QHBoxLayout,
    QLabel,
    QMainWindow,
    QMenu,
    QPushButton,
    QSystemTrayIcon,
    QTableWidget,
    QTableWidgetItem,
    QToolBar,
    QVBoxLayout,
    QWidget,
)

from ..db.database import DatabaseManager
from ..network.discovery import list_network_interfaces, detect_default_gateway
from ..network.monitor import NetworkMonitor
from ..resources.translations import translations


class MainWindow(QMainWindow):
    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("Network Vision")
        self.resize(1280, 800)
        self.db = DatabaseManager()
        self.monitor = NetworkMonitor(self.db)
        self.device_count = {"total": 0, "cameras": 0, "offline": 0, "printers": 0, "dvr": 0}
        self._setup_ui()
        self._setup_tray()
        self._setup_monitor()
        self._load_initial_state()

    def _setup_ui(self) -> None:
        self.toolbar = QToolBar("Main toolbar")
        self.toolbar.setIconSize(QSize(20, 20))
        self.addToolBar(self.toolbar)

        self.status_label = QLabel("Ready")
        self.statusBar().addWidget(self.status_label)

        self.language_action = QAction("English", self)
        self.language_action.triggered.connect(self._toggle_language)
        self.toolbar.addAction(self.language_action)

        self.dark_mode_action = QAction("Dark Mode", self)
        self.dark_mode_action.setCheckable(True)
        self.dark_mode_action.triggered.connect(self._toggle_dark_mode)
        self.toolbar.addAction(self.dark_mode_action)

        self.scan_button = QPushButton("Start Scan")
        self.scan_button.clicked.connect(self._trigger_manual_scan)

        self.stats_labels = {
            "total": QLabel("Devices: 0"),
            "cameras": QLabel("Cameras: 0"),
            "offline": QLabel("Offline: 0"),
            "printers": QLabel("Printers: 0"),
            "dvr": QLabel("DVR/NVR: 0"),
        }

        self.top_stats = QWidget()
        stats_layout = QHBoxLayout(self.top_stats)
        for label in self.stats_labels.values():
            stats_layout.addWidget(label)
        stats_layout.addStretch(1)
        stats_layout.addWidget(self.scan_button)

        self.devices_table = QTableWidget(0, 6)
        self.devices_table.setHorizontalHeaderLabels([
            "IP Address",
            "Hostname",
            "MAC",
            "Vendor",
            "Type",
            "Status",
        ])
        self.devices_table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.devices_table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)

        main_content = QWidget()
        main_layout = QVBoxLayout(main_content)
        main_layout.addWidget(self.top_stats)
        main_layout.addWidget(self.devices_table)

        self.setCentralWidget(main_content)

    def _setup_tray(self) -> None:
        self.tray_icon = QSystemTrayIcon(self)
        self.tray_icon.setIcon(QIcon.fromTheme("network-workgroup"))
        tray_menu = QMenu()
        restore_action = tray_menu.addAction("Restore")
        restore_action.triggered.connect(self.showNormal)
        quit_action = tray_menu.addAction("Quit")
        quit_action.triggered.connect(self.close)
        self.tray_icon.setContextMenu(tray_menu)
        self.tray_icon.show()

    def _setup_monitor(self) -> None:
        self.monitor.device_discovered.connect(self._on_device_discovered)
        self.monitor.device_offline.connect(self._on_device_offline)
        self.monitor.scan_started.connect(self._on_scan_started)
        self.monitor.scan_finished.connect(self._on_scan_finished)
        self.monitor.error_occurred.connect(self._on_error)
        self.monitor.initialize()
        self.monitor.start_monitoring()

    def _load_initial_state(self) -> None:
        interfaces = list_network_interfaces()
        gateway = detect_default_gateway()
        self.status_label.setText(f"Gateway: {gateway or 'Unknown'} | Interfaces: {len(interfaces)}")

    def _trigger_manual_scan(self) -> None:
        self.monitor.scan_network()

    def _toggle_language(self) -> None:
        current_language = self.language_action.text()
        if current_language == "English":
            self.language_action.setText("Arabic")
            self._apply_translation("ar")
        else:
            self.language_action.setText("English")
            self._apply_translation("en")

    def _apply_translation(self, locale: str) -> None:
        text_map = translations.get(locale, translations["en"])
        self.setWindowTitle(text_map.get("window_title", "Network Vision"))
        self.scan_button.setText(text_map.get("scan_button", "Start Scan"))
        self.language_action.setText(text_map.get("language", self.language_action.text()))
        self.dark_mode_action.setText(text_map.get("dark_mode", "Dark Mode"))

    def _toggle_dark_mode(self) -> None:
        if self.dark_mode_action.isChecked():
            self.setStyleSheet(
                "QWidget { background-color: #181818; color: #e5e5e5; }"
                "QTableWidget { background-color: #232323; color: #ffffff; }"
                "QHeaderView::section { background-color: #2c2c2c; color: #e5e5e5; }"
            )
        else:
            self.setStyleSheet("")

    def _on_device_discovered(self, device: dict) -> None:
        self._add_or_update_device_row(device)
        self.device_count["total"] += 1
        self._update_stats()

    def _on_device_offline(self, ip: str) -> None:
        self.device_count["offline"] += 1
        self._update_stats()

    def _on_scan_started(self) -> None:
        self.scan_button.setEnabled(False)
        self.status_label.setText("Scanning network...")

    def _on_scan_finished(self) -> None:
        self.scan_button.setEnabled(True)
        self.status_label.setText("Scan complete")
        self._refresh_device_table()

    def _on_error(self, error: str) -> None:
        self.status_label.setText(f"Error: {error}")

    def _add_or_update_device_row(self, device: dict) -> None:
        table = self.devices_table
        ip = device.get("ipv4", "")
        for row in range(table.rowCount()):
            if table.item(row, 0).text() == ip:
                table.setItem(row, 1, QTableWidgetItem(device.get("hostname", "")))
                table.setItem(row, 5, QTableWidgetItem(device.get("status", "")))
                return
        row = table.rowCount()
        table.insertRow(row)
        table.setItem(row, 0, QTableWidgetItem(ip))
        table.setItem(row, 1, QTableWidgetItem(device.get("hostname", "")))
        table.setItem(row, 2, QTableWidgetItem(device.get("mac", "")))
        table.setItem(row, 3, QTableWidgetItem(device.get("vendor", "")))
        table.setItem(row, 4, QTableWidgetItem(device.get("device_type", "")))
        table.setItem(row, 5, QTableWidgetItem(device.get("status", "")))

    def _refresh_device_table(self) -> None:
        devices = self.db.fetch_devices()
        self.devices_table.setRowCount(len(devices))
        for row, device in enumerate(devices):
            self.devices_table.setItem(row, 0, QTableWidgetItem(device["ipv4"] or ""))
            self.devices_table.setItem(row, 1, QTableWidgetItem(device["hostname"] or ""))
            self.devices_table.setItem(row, 2, QTableWidgetItem(device["mac"] or ""))
            self.devices_table.setItem(row, 3, QTableWidgetItem(device["vendor"] or ""))
            self.devices_table.setItem(row, 4, QTableWidgetItem(device["device_type"] or ""))
            self.devices_table.setItem(row, 5, QTableWidgetItem(device["status"] or ""))

    def _update_stats(self) -> None:
        self.stats_labels["total"].setText(f"Devices: {self.device_count['total']}")
        self.stats_labels["cameras"].setText(f"Cameras: {self.device_count['cameras']}")
        self.stats_labels["offline"].setText(f"Offline: {self.device_count['offline']}")
        self.stats_labels["printers"].setText(f"Printers: {self.device_count['printers']}")
        self.stats_labels["dvr"].setText(f"DVR/NVR: {self.device_count['dvr']}")

    def closeEvent(self, event) -> None:
        self.monitor.stop_monitoring()
        self.tray_icon.hide()
        self.db.close()
        super().closeEvent(event)
