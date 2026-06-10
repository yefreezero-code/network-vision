from PyQt6.QtCore import Qt, QRectF, QPointF, QTimer
from PyQt6.QtGui import QBrush, QColor, QPainter, QPen, QFont
from PyQt6.QtWidgets import QGraphicsItem, QGraphicsScene, QGraphicsView, QGraphicsTextItem

import math


class DeviceNode(QGraphicsItem):
    COLORS = {
        "IP Camera": QColor("#FF6B6B"),
        "DVR/NVR": QColor("#FF9F40"),
        "Desktop / Laptop": QColor("#4ECDC4"),
        "Smartphone / Tablet": QColor("#95E1D3"),
        "Printer": QColor("#F38181"),
        "Smart TV / IoT": QColor("#AA96DA"),
        "Router / Switch / WAP": QColor("#FCBAD3"),
        "Unknown": QColor("#A8A8A8"),
    }

    def __init__(self, device: dict, x: float = 0, y: float = 0):
        super().__init__()
        self.device = device
        self.radius = 30
        self.setPos(x, y)
        self.setAcceptHoverEvents(True)
        self.dragging = False
        self.device_type = device.get("device_type", "Unknown")
        self.color = self.COLORS.get(self.device_type, QColor("#A8A8A8"))

    def boundingRect(self) -> QRectF:
        return QRectF(-self.radius, -self.radius, self.radius * 2, self.radius * 2)

    def paint(self, painter: QPainter, option, widget=None):
        painter.setBrush(QBrush(self.color))
        painter.setPen(QPen(Qt.GlobalColor.white, 2))
        painter.drawEllipse(self.boundingRect())
        painter.setFont(QFont("Arial", 8))
        painter.setPen(QPen(Qt.GlobalColor.black, 1))
        painter.drawText(self.boundingRect(), Qt.AlignmentFlag.AlignCenter, self.device.get("ipv4", "?"))

    def mousePressEvent(self, event):
        self.dragging = True

    def mouseMoveEvent(self, event):
        if self.dragging:
            self.setPos(self.pos() + event.scenePos() - event.lastScenePos())

    def mouseReleaseEvent(self, event):
        self.dragging = False


class TopologyCanvas(QGraphicsView):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setRenderHints(QPainter.RenderHint.Antialiasing)
        self.scene = QGraphicsScene(self)
        self.setScene(self.scene)
        self.setDragMode(QGraphicsView.DragMode.ScrollHandDrag)
        self.setTransformationAnchor(QGraphicsView.ViewportAnchor.AnchorUnderMouse)
        self.gateway_node = None
        self.device_nodes = {}
        self._draw_placeholder()

    def _draw_placeholder(self):
        self.scene.clear()
        text = self.scene.addText("Topology map will display discovered devices here")
        text.setPos(50, 50)

    def wheelEvent(self, event):
        factor = 1.15 if event.angleDelta().y() > 0 else 0.85
        self.scale(factor, factor)

    def add_gateway_node(self, gateway_ip: str):
        self.scene.clear()
        self.gateway_node = DeviceNode(
            {"ipv4": gateway_ip, "device_type": "Router / Switch / WAP"},
            x=0, y=0
        )
        self.scene.addItem(self.gateway_node)

    def add_device(self, device: dict):
        if device["ipv4"] not in self.device_nodes:
            angle = (len(self.device_nodes) * 137.5) % 360
            radius = 150
            x = radius * math.cos(math.radians(angle))
            y = radius * math.sin(math.radians(angle))
            node = DeviceNode(device, x=x, y=y)
            self.scene.addItem(node)
            self.device_nodes[device["ipv4"]] = node
            if self.gateway_node:
                self.scene.addLine(self.gateway_node.pos().x(), self.gateway_node.pos().y(), x, y)

    def update_device(self, ip: str, device: dict):
        if ip in self.device_nodes:
            node = self.device_nodes[ip]
            node.device = device
            node.device_type = device.get("device_type", "Unknown")
            node.color = node.COLORS.get(node.device_type, QColor("#A8A8A8"))
            node.update()
