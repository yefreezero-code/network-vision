import socket
import subprocess
from dataclasses import dataclass
import psutil


@dataclass
class NetworkInterface:
    name: str
    addresses: list[str]
    gateway: str | None = None
    active: bool = False


@dataclass
class DeviceRecord:
    ipv4: str | None
    ipv6: str | None
    mac: str | None
    hostname: str | None
    ping_ms: float | None = None
    status: str = "offline"


def list_network_interfaces() -> list:
    interfaces: list[NetworkInterface] = []
    interface_stats = psutil.net_if_stats()
    for name, addrs in psutil.net_if_addrs().items():
        addresses = []
        for addr in addrs:
            if addr.family == socket.AF_INET or addr.family == socket.AF_INET6:
                addresses.append(addr.address)
        stats = interface_stats.get(name)
        active = bool(stats.isup) if stats is not None else False
        interfaces.append(NetworkInterface(name=name, addresses=addresses, active=active))
    return interfaces


def detect_default_gateway() -> str:
    try:
        if subprocess.os.name == "nt":
            result = subprocess.check_output(["route", "print", "0.0.0.0"], text=True, stderr=subprocess.DEVNULL)
            for line in result.splitlines():
                if line.strip().startswith("0.0.0.0"):
                    parts = [part for part in line.split() if part]
                    if len(parts) >= 4:
                        return parts[3]
        else:
            result = subprocess.check_output(["ip", "route"], text=True, stderr=subprocess.DEVNULL)
            for line in result.splitlines():
                if line.startswith("default"):
                    parts = line.split()
                    return parts[2]
    except Exception:
        return None
    return None


def resolve_hostname(address: str):
    try:
        return socket.getfqdn(address)
    except Exception:
        return None


def ping_host(address: str, timeout: int = 1000):
    try:
        if subprocess.os.name == "nt":
            output = subprocess.check_output(["ping", "-n", "1", "-w", str(timeout), address], text=True)
            for line in output.splitlines():
                if "Average =" in line:
                    value = line.split("Average =")[-1].strip().replace("ms", "")
                    return float(value)
        else:
            output = subprocess.check_output(["ping", "-c", "1", "-W", str(timeout // 1000), address], text=True)
            for line in output.splitlines():
                if "time=" in line:
                    value = line.split("time=")[-1].split()[0]
                    return float(value)
    except Exception:
        return None
    return None


def scan_host(address: str) -> DeviceRecord:
    hostname = resolve_hostname(address)
    ping_ms = ping_host(address)
    return DeviceRecord(
        ipv4=address,
        ipv6=None,
        mac=None,
        hostname=hostname,
        ping_ms=ping_ms,
        status="online" if ping_ms is not None else "offline",
    )
