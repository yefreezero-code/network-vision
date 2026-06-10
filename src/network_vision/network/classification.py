from typing import Optional

CAMERA_KEYWORDS = ["camera", "ip camera", "rtsp", "onvif"]
DVR_NVR_KEYWORDS = ["dvr", "nvr", "digital video recorder", "network video recorder"]
PRINTER_KEYWORDS = ["printer", "hp", "epson", "canon", "xerox"]
SMART_TV_KEYWORDS = ["smart tv", "tv", "roku", "firestick", "apple tv"]
MOBILE_KEYWORDS = ["phone", "tablet", "android", "iphone", "ipad"]
NETWORK_KEYWORDS = ["router", "switch", "access point", "ap", "gateway"]


def classify_device(hostname: Optional[str], vendor: Optional[str], services: list[str]) -> str:
    source = " ".join(filter(None, [hostname, vendor] + services)).lower()
    if any(keyword in source for keyword in CAMERA_KEYWORDS):
        return "IP Camera"
    if any(keyword in source for keyword in DVR_NVR_KEYWORDS):
        return "DVR/NVR"
    if any(keyword in source for keyword in PRINTER_KEYWORDS):
        return "Printer"
    if any(keyword in source for keyword in SMART_TV_KEYWORDS):
        return "Smart TV / IoT"
    if any(keyword in source for keyword in MOBILE_KEYWORDS):
        return "Smartphone / Tablet"
    if any(keyword in source for keyword in NETWORK_KEYWORDS):
        return "Router / Switch / WAP"
    if vendor and "windows" in vendor.lower():
        return "Desktop / Laptop"
    return "Unknown"


def detect_services(port_map: dict[int, str]) -> list[str]:
    services = []
    for port, service in port_map.items():
        normalized = service.lower()
        if port in (80, 443) or "http" in normalized:
            services.append("HTTP/HTTPS")
        elif port in (22, 2222) or "ssh" in normalized:
            services.append("SSH")
        elif port in (21, 2121) or "ftp" in normalized:
            services.append("FTP")
        elif port in (3389,) or "rdp" in normalized:
            services.append("RDP")
        elif port in (445, 139) or "smb" in normalized:
            services.append("SMB")
        elif port in (53,) or "dns" in normalized:
            services.append("DNS")
        elif port in (554, 8554) or "rtsp" in normalized:
            services.append("RTSP")
    return list(dict.fromkeys(services))
