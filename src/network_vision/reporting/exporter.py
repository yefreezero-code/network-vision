import csv
from datetime import datetime
from pathlib import Path
from typing import Optional

import pandas as pd
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet

from ..db.database import DatabaseManager


class ReportExporter:
    def __init__(self, db: DatabaseManager) -> None:
        self.db = db

    def export_csv(self, output_path: str) -> bool:
        try:
            devices = self.db.fetch_devices()
            with open(output_path, "w", newline="") as csvfile:
                fieldnames = ["IP Address", "Hostname", "MAC", "Vendor", "Type", "Status", "First Seen", "Last Seen"]
                writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
                writer.writeheader()
                for device in devices:
                    writer.writerow({
                        "IP Address": device["ipv4"] or "",
                        "Hostname": device["hostname"] or "",
                        "MAC": device["mac"] or "",
                        "Vendor": device["vendor"] or "",
                        "Type": device["device_type"] or "",
                        "Status": device["status"] or "",
                        "First Seen": device["first_seen"] or "",
                        "Last Seen": device["last_seen"] or "",
                    })
            return True
        except Exception:
            return False

    def export_excel(self, output_path: str) -> bool:
        try:
            devices = self.db.fetch_devices()
            data = []
            for device in devices:
                data.append({
                    "IP Address": device["ipv4"] or "",
                    "Hostname": device["hostname"] or "",
                    "MAC": device["mac"] or "",
                    "Vendor": device["vendor"] or "",
                    "Device Type": device["device_type"] or "",
                    "Status": device["status"] or "",
                    "Ping (ms)": device["ping_ms"] or 0,
                    "First Seen": device["first_seen"] or "",
                    "Last Seen": device["last_seen"] or "",
                })
            df = pd.DataFrame(data)
            df.to_excel(output_path, index=False, sheet_name="Devices")
            return True
        except Exception:
            return False

    def export_pdf(self, output_path: str) -> bool:
        try:
            devices = self.db.fetch_devices()
            doc = SimpleDocTemplate(output_path, pagesize=letter)
            story = []
            styles = getSampleStyleSheet()
            story.append(Paragraph(f"Network Vision Report - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}", styles['Title']))
            story.append(Spacer(1, 12))

            data = [["IP Address", "Hostname", "MAC", "Vendor", "Type", "Status"]]
            for device in devices:
                data.append([
                    device["ipv4"] or "",
                    device["hostname"] or "",
                    device["mac"] or "",
                    device["vendor"] or "",
                    device["device_type"] or "",
                    device["status"] or "",
                ])

            table = Table(data)
            table.setStyle(TableStyle([
                ("BACKGROUND", (0, 0), (-1, 0), colors.grey),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.whitesmoke),
                ("ALIGN", (0, 0), (-1, -1), "CENTER"),
                ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
                ("FONTSIZE", (0, 0), (-1, 0), 14),
                ("BOTTOMPADDING", (0, 0), (-1, 0), 12),
                ("BACKGROUND", (0, 1), (-1, -1), colors.beige),
                ("GRID", (0, 0), (-1, -1), 1, colors.black),
            ]))
            story.append(table)
            doc.build(story)
            return True
        except Exception:
            return False
