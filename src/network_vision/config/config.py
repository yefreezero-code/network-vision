import json
from pathlib import Path
from typing import Any, Optional


class ConfigManager:
    def __init__(self, config_path: Optional[str] = None) -> None:
        self.config_file = Path(config_path or Path.home() / ".network_vision" / "config.json")
        self.config_file.parent.mkdir(parents=True, exist_ok=True)
        self.config = self._load_config()

    def _load_config(self) -> dict[str, Any]:
        if self.config_file.exists():
            try:
                with open(self.config_file) as f:
                    return json.load(f)
            except Exception:
                return self._default_config()
        return self._default_config()

    def _default_config(self) -> dict:
        return {
            "language": "en",
            "dark_mode": False,
            "scan_interval": 30,
            "threads": 16,
            "minimize_to_tray": True,
            "auto_start_scan": True,
            "notification_on_device_connect": True,
            "notification_on_device_disconnect": True,
        }

    def save(self) -> bool:
        try:
            with open(self.config_file, "w") as f:
                json.dump(self.config, f, indent=2)
            return True
        except Exception:
            return False

    def get(self, key: str, default = None):
        return self.config.get(key, default)

    def set(self, key: str, value: Any) -> None:
        self.config[key] = value
        self.save()

    def update(self, updates: dict) -> None:
        self.config.update(updates)
        self.save()
