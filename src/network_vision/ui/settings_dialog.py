from PyQt6.QtWidgets import (
    QDialog,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QSpinBox,
    QCheckBox,
    QPushButton,
    QComboBox,
)


class SettingsDialog(QDialog):
    def __init__(self, config, parent=None):
        super().__init__(parent)
        self.config = config
        self.setWindowTitle("Settings")
        self.setGeometry(100, 100, 400, 300)
        self._setup_ui()

    def _setup_ui(self):
        layout = QVBoxLayout()

        scan_interval_layout = QHBoxLayout()
        scan_interval_layout.addWidget(QLabel("Scan Interval (seconds):"))
        self.scan_interval_spin = QSpinBox()
        self.scan_interval_spin.setMinimum(10)
        self.scan_interval_spin.setMaximum(300)
        self.scan_interval_spin.setValue(self.config.get("scan_interval", 30))
        scan_interval_layout.addWidget(self.scan_interval_spin)
        layout.addLayout(scan_interval_layout)

        threads_layout = QHBoxLayout()
        threads_layout.addWidget(QLabel("Scan Threads:"))
        self.threads_spin = QSpinBox()
        self.threads_spin.setMinimum(1)
        self.threads_spin.setMaximum(64)
        self.threads_spin.setValue(self.config.get("threads", 16))
        threads_layout.addWidget(self.threads_spin)
        layout.addLayout(threads_layout)

        language_layout = QHBoxLayout()
        language_layout.addWidget(QLabel("Language:"))
        self.language_combo = QComboBox()
        self.language_combo.addItems(["English", "Arabic"])
        self.language_combo.setCurrentText("English" if self.config.get("language") == "en" else "Arabic")
        language_layout.addWidget(self.language_combo)
        layout.addLayout(language_layout)

        self.dark_mode_check = QCheckBox("Dark Mode")
        self.dark_mode_check.setChecked(self.config.get("dark_mode", False))
        layout.addWidget(self.dark_mode_check)

        self.minimize_tray_check = QCheckBox("Minimize to Tray")
        self.minimize_tray_check.setChecked(self.config.get("minimize_to_tray", True))
        layout.addWidget(self.minimize_tray_check)

        self.auto_scan_check = QCheckBox("Auto-start Scanning")
        self.auto_scan_check.setChecked(self.config.get("auto_start_scan", True))
        layout.addWidget(self.auto_scan_check)

        button_layout = QHBoxLayout()
        save_button = QPushButton("Save")
        save_button.clicked.connect(self.accept)
        cancel_button = QPushButton("Cancel")
        cancel_button.clicked.connect(self.reject)
        button_layout.addWidget(save_button)
        button_layout.addWidget(cancel_button)

        layout.addStretch()
        layout.addLayout(button_layout)
        self.setLayout(layout)

    def get_settings(self):
        return {
            "scan_interval": self.scan_interval_spin.value(),
            "threads": self.threads_spin.value(),
            "language": "en" if self.language_combo.currentText() == "English" else "ar",
            "dark_mode": self.dark_mode_check.isChecked(),
            "minimize_to_tray": self.minimize_tray_check.isChecked(),
            "auto_start_scan": self.auto_scan_check.isChecked(),
        }
