import ipaddress
import subprocess
import threading
import time
from collections.abc import Callable

from .discovery import NetworkInterface, DeviceRecord, resolve_hostname, ping_host


class SubnetScanner:
    def __init__(self, gateway: str, subnet_mask: str = "255.255.255.0") -> None:
        self.gateway = gateway
        self.subnet_mask = subnet_mask
        self._generate_subnet()
        self.running = False
        self.callback: Callable | None = None

    def _generate_subnet(self) -> None:
        try:
            net = ipaddress.ip_network(f"{self.gateway}/{self.subnet_mask}", strict=False)
            self.hosts = list(net.hosts())
        except Exception:
            self.hosts = []

    def set_discovery_callback(self, callback: Callable) -> None:
        self.callback = callback

    def scan_arp(self, interface: NetworkInterface) -> dict:
        results: dict[str, str] = {}
        if not interface.addresses:
            return results
        try:
            if subprocess.os.name == "nt":
                output = subprocess.check_output(["arp", "-a"], text=True)
                for line in output.splitlines():
                    parts = line.split()
                    if len(parts) >= 3:
                        ip = parts[0]
                        mac = parts[1]
                        results[ip] = mac
            else:
                output = subprocess.check_output(["arp", "-n"], text=True)
                for line in output.splitlines():
                    if "(" in line and ")" in line:
                        parts = line.split()
                        if len(parts) >= 3:
                            ip = parts[1].strip("()")
                            mac = parts[3]
                            results[ip] = mac
        except Exception:
            pass
        return results

    def scan_hosts_threaded(self, interface: NetworkInterface, num_threads: int = 10) -> list:
        devices: list[DeviceRecord] = []
        arp_map = self.scan_arp(interface)
        self.running = True
        lock = threading.Lock()

        def worker(ip_list):
            for ip in ip_list:
                if not self.running:
                    break
                record = DeviceRecord(ipv4=str(ip), ipv6=None, mac=arp_map.get(str(ip)), hostname=None)
                record.ping_ms = ping_host(str(ip), timeout=500)
                if record.ping_ms is not None:
                    record.hostname = resolve_hostname(str(ip))
                    record.status = "online"
                    with lock:
                        devices.append(record)
                    if self.callback:
                        self.callback(record)

        chunk_size = max(1, len(self.hosts) // num_threads)
        threads = []
        for i in range(0, len(self.hosts), chunk_size):
            chunk = self.hosts[i : i + chunk_size]
            thread = threading.Thread(target=worker, args=(chunk,))
            threads.append(thread)
            thread.start()

        for thread in threads:
            thread.join()

        self.running = False
        return devices

    def stop(self) -> None:
        self.running = False
