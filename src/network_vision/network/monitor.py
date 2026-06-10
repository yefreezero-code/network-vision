import threading
import time
from typing import Optional

from PyQt6.QtCore import QObject, pyqtSignal

from ..db.database import DatabaseManager
from .discovery import NetworkInterface, detect_default_gateway, list_network_interfaces
from .subnet_scanner import SubnetScanner


class NetworkMonitor(QObject):
    device_discovered = pyqtSignal(dict)
    device_offline = pyqtSignal(str)
    scan_started = pyqtSignal()
    scan_finished = pyqtSignal()
    error_occurred = pyqtSignal(str)

    def __init__(self, db: DatabaseManager) -> None:
        super().__init__()
        self.db = db
        self.scanner: Optional[SubnetScanner] = None
        self.monitor_thread: Optional[threading.Thread] = None
        self.running = False
        self.selected_interface: Optional[NetworkInterface] = None
        self.gateway: Optional[str] = None
        self.scan_interval = 30

    def initialize(self) -> None:
        interfaces = list_network_interfaces()
        if interfaces:
            active_interfaces = [i for i in interfaces if i.active]
            self.selected_interface = active_interfaces[0] if active_interfaces else interfaces[0]
            self.gateway = detect_default_gateway()

    def set_interface(self, interface_name: str) -> None:
        interfaces = list_network_interfaces()
        for iface in interfaces:
            if iface.name == interface_name:
                self.selected_interface = iface
                break

    def start_monitoring(self) -> None:
        if self.running:
            return
        self.running = True
        self.monitor_thread = threading.Thread(target=self._monitor_loop, daemon=True)
        self.monitor_thread.start()

    def stop_monitoring(self) -> None:
        self.running = False
        if self.scanner:
            self.scanner.stop()
        if self.monitor_thread:
            self.monitor_thread.join(timeout=5)

    def _monitor_loop(self) -> None:
        while self.running:
            try:
                self.scan_network()
                time.sleep(self.scan_interval)
            except Exception as e:
                self.error_occurred.emit(f"Monitor error: {str(e)}")

    def scan_network(self) -> None:
        if not self.selected_interface or not self.gateway:
            self.error_occurred.emit("No interface or gateway selected")
            return

        self.scan_started.emit()
        try:
            self.scanner = SubnetScanner(self.gateway)
            self.scanner.set_discovery_callback(self._on_device_discovered)
            devices = self.scanner.scan_hosts_threaded(self.selected_interface, num_threads=16)
            for device in devices:
                device_dict = {
                    "ipv4": device.ipv4,
                    "ipv6": device.ipv6,
                    "mac": device.mac,
                    "hostname": device.hostname or "Unknown",
                    "status": device.status,
                    "ping_ms": device.ping_ms,
                }
                self.db.add_or_update_device(device_dict)
        except Exception as e:
            self.error_occurred.emit(f"Scan error: {str(e)}")
        finally:
            self.scan_finished.emit()

    def _on_device_discovered(self, device) -> None:
        device_dict = {
            "ipv4": device.ipv4,
            "ipv6": device.ipv6,
            "mac": device.mac,
            "hostname": device.hostname or "Unknown",
            "status": device.status,
            "ping_ms": device.ping_ms,
        }
        self.device_discovered.emit(device_dict)
