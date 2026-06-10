from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QTableWidget,
    QTableWidgetItem,
    QLineEdit,
    QPushButton,
)


class EventLogViewer(QWidget):
    def __init__(self, db):
        super().__init__()
        self.db = db
        self._setup_ui()
        self._load_events()

    def _setup_ui(self):
        layout = QVBoxLayout()
        header_layout = QHBoxLayout()
        header_layout.addWidget(QLabel("Event Log"))
        self.search_box = QLineEdit()
        self.search_box.setPlaceholderText("Search events...")
        self.search_box.textChanged.connect(self._filter_events)
        header_layout.addWidget(self.search_box)
        refresh_button = QPushButton("Refresh")
        refresh_button.clicked.connect(self._load_events)
        header_layout.addWidget(refresh_button)
        layout.addLayout(header_layout)

        self.event_table = QTableWidget(0, 4)
        self.event_table.setHorizontalHeaderLabels([
            "Time",
            "Event Type",
            "Message",
            "Device IP",
        ])
        self.event_table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.event_table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        layout.addWidget(self.event_table)
        self.setLayout(layout)

    def _load_events(self):
        events = self.db.fetch_events(limit=500)
        self.event_table.setRowCount(len(events))
        for row, event in enumerate(events):
            self.event_table.setItem(row, 0, QTableWidgetItem(event["event_time"] or ""))
            self.event_table.setItem(row, 1, QTableWidgetItem(event["event_type"] or ""))
            self.event_table.setItem(row, 2, QTableWidgetItem(event["message"] or ""))
            self.event_table.setItem(row, 3, QTableWidgetItem(""))

    def _filter_events(self):
        search_text = self.search_box.text().lower()
        for row in range(self.event_table.rowCount()):
            visible = False
            for col in range(self.event_table.columnCount() - 1):
                item = self.event_table.item(row, col)
                if item and search_text in item.text().lower():
                    visible = True
                    break
            self.event_table.setRowHidden(row, not visible)
