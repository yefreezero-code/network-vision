#!/usr/bin/env python
"""PyInstaller build script for Network Vision executable."""

import os
import sys
from pathlib import Path
import PyInstaller.__main__


def build_executable():
    root_dir = Path(__file__).parent
    src_dir = root_dir / "src"
    dist_dir = root_dir / "dist"
    build_dir = root_dir / "build"

    pyinstaller_args = [
        str(root_dir / "main.py"),
        "--name=NetworkVision",
        f"--distpath={dist_dir}",
        f"--workpath={build_dir}",
        "--onefile",
        "--windowed",
        "--hidden-import=PyQt6",
        "--hidden-import=psutil",
        "--hidden-import=scapy",
        "--hidden-import=nmap",
        "--hidden-import=pandas",
        "--hidden-import=openpyxl",
        "--hidden-import=reportlab",
    ]

    pyinstaller_args = [arg for arg in pyinstaller_args if arg]

    print(f"Building Network Vision executable...")
    print(f"Arguments: {pyinstaller_args}")

    try:
        PyInstaller.__main__.run(pyinstaller_args)
        exe_path = dist_dir / "NetworkVision.exe"
        if exe_path.exists():
            print(f"\n✓ Build successful! Executable: {exe_path}")
            return True
        else:
            print(f"\n✗ Build completed but executable not found at {exe_path}")
            return False
    except Exception as e:
        print(f"\n✗ Build failed: {str(e)}")
        return False


if __name__ == "__main__":
    success = build_executable()
    sys.exit(0 if success else 1)
