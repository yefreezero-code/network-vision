import socket
import subprocess
from typing import Optional


class CameraDetector:
    COMMON_PORTS = {
        80: "HTTP",
        443: "HTTPS",
        554: "RTSP",
        8554: "RTSP Alternate",
        8080: "HTTP Alternate",
        8443: "HTTPS Alternate",
    }

    @staticmethod
    def detect_onvif(ip: str, port: int = 8080, timeout: int = 2) -> bool:
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(timeout)
            result = sock.connect_ex((ip, port))
            sock.close()
            return result == 0
        except Exception:
            return False

    @staticmethod
    def detect_rtsp(ip: str, port: int = 554, timeout: int = 2) -> bool:
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(timeout)
            result = sock.connect_ex((ip, port))
            sock.close()
            return result == 0
        except Exception:
            return False

    @staticmethod
    def scan_camera_services(ip: str) -> dict[int, str]:
        open_ports = {}
        for port in CameraDetector.COMMON_PORTS.keys():
            try:
                sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                sock.settimeout(0.5)
                result = sock.connect_ex((ip, port))
                sock.close()
                if result == 0:
                    open_ports[port] = CameraDetector.COMMON_PORTS[port]
            except Exception:
                pass
        return open_ports


class DVRDetector:
    COMMON_PORTS = {
        80: "HTTP",
        443: "HTTPS",
        5000: "DVR Web",
        5001: "DVR Web Alt",
        8000: "DVR Web",
        8080: "DVR Web Alt",
    }

    @staticmethod
    def scan_dvr_services(ip: str) -> dict[int, str]:
        open_ports = {}
        for port in DVRDetector.COMMON_PORTS.keys():
            try:
                sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                sock.settimeout(0.5)
                result = sock.connect_ex((ip, port))
                sock.close()
                if result == 0:
                    open_ports[port] = DVRDetector.COMMON_PORTS[port]
            except Exception:
                pass
        return open_ports
