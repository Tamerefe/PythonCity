"""The waterfront language switch, drawn in the map's pixel coordinates."""
from PyQt5.QtCore import QPoint, QRect, Qt, QVariantAnimation, pyqtSignal
from PyQt5.QtGui import QColor, QFont, QPainter, QPolygon
from PyQt5.QtWidgets import QPushButton

from neighborhood import BLUE, CLAY, FOAM, GOLD, INK, PAPER, PEACH, RED, SLATE


def tourist(painter, x, y, shirt, step):
    painter.save()
    painter.translate(x, y)
    painter.fillRect(-3, -11, 6, 5, QColor(INK))
    painter.fillRect(-2, -10, 4, 4, QColor(PEACH))
    painter.fillRect(-3, -9, 1, 1, QColor(INK))
    painter.fillRect(-3, -13, 6, 3, QColor(GOLD))
    painter.fillRect(-5, -11, 9, 1, QColor(INK))
    painter.fillRect(-3, -6, 6, 5, QColor(INK))
    painter.fillRect(-2, -6, 4, 4, QColor(shirt))
    painter.fillRect(2, -5, 3, 4, QColor(CLAY))
    painter.fillRect(-3, -2, 2, 2-step, QColor(INK))
    painter.fillRect(1, -2, 2, 1+step, QColor(INK))
    painter.restore()


class Ferry(QPushButton):
    arrived = pyqtSignal()
    APPROACH = 720
    DEPART = 1950
    DURATION = 2600

    def __init__(self, parent):
        super().__init__(parent)
        self.scale = parent.scale
        self.setFocusPolicy(Qt.NoFocus)
        self.setCursor(Qt.PointingHandCursor)
        self.setShortcut("Ctrl+L")
        self.voyage = QVariantAnimation(self)
        self.voyage.setStartValue(0)
        self.voyage.setEndValue(self.DURATION)
        self.voyage.setDuration(self.DURATION)
        self.voyage.valueChanged.connect(self.advance)
        self.voyage.finished.connect(self.reset)
        self.clicked.connect(self.sail)
        self.reset()

    def set_destination(self, turkish):
        self.destination = "English" if turkish else "Türkçe"
        tip = "İngilizceye geç" if turkish else "Switch to Turkish"
        self.setAccessibleName(tip)
        self.setToolTip(tip + " (Ctrl+L)")
        self.update()

    def reset(self):
        self.elapsed = 0
        self.landed = False
        self.setEnabled(True)
        self.advance(0)

    def sail(self):
        self.setEnabled(False)
        self.voyage.start()

    def advance(self, ms):
        self.elapsed = ms
        distance = min(ms / self.APPROACH, 1, (self.DURATION-ms)/(self.DURATION-self.DEPART))
        x = 437 - round(35 * distance)
        y = 235 + round(12 * distance)
        self.setGeometry(round((x-36)*self.scale), round((y-53)*self.scale),
                         round(72*self.scale), round(68*self.scale))
        if ms >= self.APPROACH and not self.landed:
            self.landed = True
            self.arrived.emit()
        self.update()
        self.parentWidget().update()

    def passengers(self, painter):
        for index, color in enumerate((RED, BLUE, PAPER)):
            progress = (self.elapsed-self.APPROACH-index*220)/1130
            if 0 <= progress <= 1:
                x = round(374-72*progress)
                y = round(244-29*progress)
                tourist(painter, x, y, color, int(progress*12) % 2)

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setFont(QFont("Segoe UI", 10, QFont.Bold))
        label = self.destination
        if self.landed:
            label = "Merhaba!" if self.destination == "English" else "Hello!"
        box = QRect(0, 0, painter.fontMetrics().horizontalAdvance(label)+18, 24)
        box.moveCenter(QPoint(self.width()//2, 13))
        painter.fillRect(box, QColor(INK))
        painter.fillRect(box.adjusted(2, 2, -2, -2), QColor(GOLD if self.underMouse() else PAPER))
        painter.setPen(QColor(INK))
        painter.drawText(box, Qt.AlignCenter, label)
        painter.scale(self.scale, self.scale)
        painter.translate(36, 53)
        painter.setPen(Qt.NoPen)

        def rect(x, y, w, h, color):
            painter.fillRect(x, y, w, h, QColor(color))

        def hull(color, points):
            painter.setBrush(QColor(color))
            painter.drawPolygon(QPolygon([QPoint(x, y) for x, y in points]))

        rect(-24, 8, 48, 2, FOAM)
        rect(-31, 6, 11, 1, PAPER)
        rect(19, 5, 15, 1, FOAM)
        rect(8, -29, 9, 17, INK)
        rect(9, -27, 7, 11, RED)
        rect(9, -24, 7, 3, PAPER)
        rect(-6, -33, 1, 20, INK)
        rect(-5, -33, 10, 6, RED if self.destination == "Türkçe" else BLUE)
        rect(-4, -31, 4, 2, PAPER)
        rect(-15, -20, 32, 11, INK)
        rect(-14, -19, 30, 9, PAPER)
        rect(-17, -21, 36, 2, INK)
        for x in range(-12, 14, 7):
            rect(x, -18, 5, 6, SLATE)
        rect(-23, -11, 47, 12, INK)
        rect(-22, -10, 45, 10, PAPER)
        for x in range(-19, 22, 7):
            rect(x, -8, 4, 5, BLUE)
        for index, color in enumerate((RED, BLUE, PAPER)):
            if self.elapsed < self.APPROACH+index*220:
                tourist(painter, -28+index*8, 0, color, 0)
        hull(INK, [(-35, -3), (30, -3), (25, 8), (-23, 8)])
        hull(RED, [(-31, -2), (28, -2), (24, 5), (-23, 5)])
        rect(-26, 0, 52, 2, PAPER)
        for x in (-19, 14):
            rect(x, -4, 7, 8, INK)
            rect(x+2, -2, 3, 4, RED)
