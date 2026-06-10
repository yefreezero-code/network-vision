from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QTableWidget,
    QTableWidgetItem,
)


class CameraDashboard(QWidget):
    def __init__(self):
        super().__init__()
        self._setup_ui()

    def _setup_ui(self):
        layout = QVBoxLayout()
        layout.addWidget(QLabel("IP Cameras"))
        self.camera_table = QTableWidget(0, 5)
        self.camera_table.setHorizontalHeaderLabels([
            "IP Address",
            "Hostname",
            "Vendor",
            "ONVIF Support",
            "RTSP Support",
        ])
        layout.addWidget(self.camera_table)
        self.setLayout(layout)

    def add_camera(self, camera: dict):
        row = self.camera_table.rowCount()
        self.camera_table.insertRow(row)
        self.camera_table.setItem(row, 0, QTableWidgetItem(camera.get("ipv4", "")))
        self.camera_table.setItem(row, 1, QTableWidgetItem(camera.get("hostname", "")))
        self.camera_table.setItem(row, 2, QTableWidgetItem(camera.get("vendor", "")))
        self.camera_table.setItem(row, 3, QTableWidgetItem("Yes" if camera.get("onvif") else "No"))
        self.camera_table.setItem(row, 4, QTableWidgetItem("Yes" if camera.get("rtsp") else "No"))


class DVRDashboard(QWidget):
    def __init__(self):
        super().__init__()
        self._setup_ui()

    def _setup_ui(self):
        layout = QVBoxLayout()
        layout.addWidget(QLabel("DVR/NVR Systems"))
        self.dvr_table = QTableWidget(0, 4)
        self.dvr_table.setHorizontalHeaderLabels([
            "IP Address",
            "Hostname",
            "Vendor",
            "Status",
        ])
        layout.addWidget(self.dvr_table)
        self.setLayout(layout)

    def add_dvr(self, dvr: dict):
        row = self.dvr_table.rowCount()
        self.dvr_table.insertRow(row)
        self.dvr_table.setItem(row, 0, QTableWidgetItem(dvr.get("ipv4", "")))
        self.dvr_table.setItem(row, 1, QTableWidgetItem(dvr.get("hostname", "")))
        self.dvr_table.setItem(row, 2, QTableWidgetItem(dvr.get("vendor", "")))
        self.dvr_table.setItem(row, 3, QTableWidgetItem(dvr.get("status", "")))
