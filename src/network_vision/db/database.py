import sqlite3
from pathlib import Path
from typing import Optional, Any


class DatabaseManager:
    def __init__(self, db_path: Optional[str] = None) -> None:
        self.db_file = Path(db_path or Path.cwd() / "network_vision.db")
        self.connection = sqlite3.connect(self.db_file, check_same_thread=False)
        self.connection.row_factory = sqlite3.Row
        self._create_schema()

    def _create_schema(self) -> None:
        cursor = self.connection.cursor()
        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS interfaces (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT UNIQUE NOT NULL,
                address TEXT,
                gateway TEXT,
                active INTEGER DEFAULT 1,
                last_seen TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
            """
        )
        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS devices (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                ipv4 TEXT,
                ipv6 TEXT,
                mac TEXT,
                hostname TEXT,
                vendor TEXT,
                device_type TEXT,
                first_seen TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                last_seen TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                status TEXT DEFAULT 'offline',
                uptime_seconds INTEGER DEFAULT 0,
                ping_ms REAL DEFAULT 0.0,
                extra TEXT
            )
            """
        )
        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS events (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                event_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                event_type TEXT NOT NULL,
                message TEXT NOT NULL,
                device_id INTEGER,
                FOREIGN KEY(device_id) REFERENCES devices(id)
            )
            """
        )
        self.connection.commit()

    def add_or_update_device(self, device: dict[str, Any]) -> int:
        cursor = self.connection.cursor()
        cursor.execute(
            "SELECT id FROM devices WHERE mac = ? OR ipv4 = ?",
            (device.get("mac"), device.get("ipv4")),
        )
        row = cursor.fetchone()
        if row:
            device_id = row["id"]
            cursor.execute(
                """
                UPDATE devices
                SET hostname = ?, vendor = ?, device_type = ?, last_seen = CURRENT_TIMESTAMP,
                    status = ?, uptime_seconds = ?, ping_ms = ?, extra = ?
                WHERE id = ?
                """,
                (
                    device.get("hostname"),
                    device.get("vendor"),
                    device.get("device_type"),
                    device.get("status", "online"),
                    device.get("uptime_seconds", 0),
                    device.get("ping_ms", 0.0),
                    device.get("extra"),
                    device_id,
                ),
            )
        else:
            cursor.execute(
                """
                INSERT INTO devices (ipv4, ipv6, mac, hostname, vendor, device_type, status, uptime_seconds, ping_ms, extra)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    device.get("ipv4"),
                    device.get("ipv6"),
                    device.get("mac"),
                    device.get("hostname"),
                    device.get("vendor"),
                    device.get("device_type"),
                    device.get("status", "online"),
                    device.get("uptime_seconds", 0),
                    device.get("ping_ms", 0.0),
                    device.get("extra"),
                ),
            )
            device_id = cursor.lastrowid
        self.connection.commit()
        return device_id

    def add_event(self, event_type: str, message: str, device_id: Optional[int] = None) -> int:
        cursor = self.connection.cursor()
        cursor.execute(
            "INSERT INTO events (event_type, message, device_id) VALUES (?, ?, ?)",
            (event_type, message, device_id),
        )
        self.connection.commit()
        return cursor.lastrowid

    def fetch_devices(self) -> list[sqlite3.Row]:
        cursor = self.connection.cursor()
        cursor.execute("SELECT * FROM devices ORDER BY last_seen DESC")
        return cursor.fetchall()

    def fetch_events(self, limit: int = 100) -> list[sqlite3.Row]:
        cursor = self.connection.cursor()
        cursor.execute("SELECT * FROM events ORDER BY event_time DESC LIMIT ?", (limit,))
        return cursor.fetchall()

    def close(self) -> None:
        self.connection.close()
