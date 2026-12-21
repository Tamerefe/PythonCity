import codecs
import re
import sys
from pathlib import Path

from PyQt5.QtCore import QProcess, QProcessEnvironment, QRect, QSettings, Qt, QTimer
from PyQt5.QtGui import QColor, QFont, QIcon, QPainter, QTextCursor
from PyQt5.QtWidgets import (
    QApplication, QDialog, QLabel, QLineEdit, QPlainTextEdit, QPushButton,
    QVBoxLayout, QWidget,
)

from neighborhood import HEIGHT, INK, LOTS, PAPER, WIDTH, Waterfront
from ferry import Ferry


TURKISH = {
    "1": ("Sinema", "Film ara veya emojilerden film tahmin et."),
    "2": ("Restoran", "Masa hesaplarını ve işlem geçmişini gör."),
    "3": ("Kütüphane", "Kitap ödünç al, iade et veya kronometreyi aç."),
    "4": ("Pastane", "Bir günlük müşteri trafiğini canlandır."),
    "5": ("Veteriner", "Hayvan kayıtlarına bak veya yaş hesapla."),
    "6": ("Okul", "Not hesapla, matematik araçlarını veya elementleri keşfet."),
    "7": ("Konsolosluk", "Ülkeleri, haritaları ve hava durumunu keşfet."),
    "8": ("MyLifeSim", "Bir karakterin hayatında yıl yıl ilerle."),
}

ENGLISH = {
    "1": ("Cinema", "Look up a movie or guess a title from emojis."),
    "2": ("Restaurant", "View table balances and transaction history."),
    "3": ("Library", "Borrow or return books, or start the stopwatch."),
    "4": ("Bakery", "Simulate a day at the bakery."),
    "5": ("Vet clinic", "Manage pet records or calculate a pet's age."),
    "6": ("School", "Explore grades, math tools and the periodic table."),
    "7": ("Consulate", "Explore countries, maps and weather."),
    "8": ("MyLifeSim", "Follow a character's life one year at a time."),
}


class Console(QDialog):
    def __init__(self, parent, key):
        super().__init__(parent)
        self.tr_mode = parent.language == "tr"
        self.setWindowTitle("PythonCity  /  " + parent.info[key][0])
        self.resize(690, 448)
        layout = QVBoxLayout(self)
        self.output = QPlainTextEdit(readOnly=True)
        self.output.setFont(QFont("Consolas", 11))
        self.output.setMaximumBlockCount(3000)
        self.output.setStyleSheet("background:#303040;color:#ffedc5;padding:8px")
        self.entry = QLineEdit(placeholderText="Yanıtını yaz ve Enter'a bas" if self.tr_mode else "Type your answer and press Enter")
        self.entry.returnPressed.connect(self.send)
        back = QPushButton("Şehre dön" if self.tr_mode else "Back to town")
        back.setAutoDefault(False)
        back.clicked.connect(self.reject)
        for widget in (self.output, self.entry, back):
            layout.addWidget(widget)
        self.entry.setFocus()
        self.decoder = codecs.getincrementaldecoder("utf-8")("replace")
        self.process = QProcess(self)
        self.process.setProcessChannelMode(QProcess.MergedChannels)
        env = QProcessEnvironment.systemEnvironment()
        env.insert("PYTHONIOENCODING", "utf-8")
        env.insert("PYTHONUNBUFFERED", "1")
        env.insert("PYTHONCITY_LANG", parent.language)
        env.insert("TERM", "dumb")
        self.process.setProcessEnvironment(env)
        self.process.readyReadStandardOutput.connect(self.read)
        self.process.finished.connect(self.finished_app)
        self.process.errorOccurred.connect(self.process_error)
        script = parent.root / (parent.places[key][1] or "Main/main.py")
        self.process.setWorkingDirectory(str(script.parent))
        args = [str(script)]
        if key == "6":
            args.append("--school")
        self.process.start(sys.executable, args)

    def write(self, text):
        self.output.moveCursor(QTextCursor.End)
        self.output.insertPlainText(text)
        self.output.ensureCursorVisible()

    def read(self):
        raw = bytes(self.process.readAllStandardOutput())
        text = self.decoder.decode(raw).replace("\r", "")
        self.write(re.sub(r"\x1b\[[0-9;]*m", "", text))

    def send(self):
        line = self.entry.text() + "\n"
        self.entry.clear()
        self.write(line)
        self.process.write(line.encode("utf-8"))

    def process_error(self, error):
        if error == QProcess.FailedToStart:
            self.write(self.process.errorString())
            self.entry.setEnabled(False)

    def finished_app(self, code, status):
        self.read()
        self.entry.setEnabled(False)
        if code:
            self.write("\nUygulama hata ile kapandı. Bağımlılıkları kontrol et." if self.tr_mode
                       else "\nThe application closed with an error. Check its dependencies.")
        else:
            self.write("\nUygulama tamamlandı." if self.tr_mode else "\nApplication finished.")

    def done(self, result):
        if self.process.state() != QProcess.NotRunning:
            self.process.closeWriteChannel()
            if not self.process.waitForFinished(300):
                self.process.kill()
                self.process.waitForFinished(1000)
        super().done(result)


class City(QWidget):
    def __init__(self, root, places):
        super().__init__()
        self.root = Path(root)
        self.places = places
        self.settings = QSettings("PythonCity", "PythonCity")
        screen = QApplication.primaryScreen().availableGeometry()
        self.scale = min(2, (screen.width()-24)/WIDTH, (screen.height()-100)/HEIGHT)
        self.setFixedSize(round(WIDTH*self.scale), round(HEIGHT*self.scale)+46)
        self.setMouseTracking(True)
        self.art = Waterfront()
        self.selected = None
        self.tick = 0
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.animate)
        self.timer.start(240)
        self.hint = QLabel(self)
        self.hint.setAttribute(Qt.WA_TransparentForMouseEvents)
        self.hint.setGeometry(0, self.height()-46, self.width(), 46)
        self.hint.setStyleSheet("background:#303040;color:#ffedc5;padding:0 10px 0 52px;font:15px 'Segoe UI'")
        self.hint.setWordWrap(True)
        logo = QLabel(self)
        logo.setGeometry(12, self.height()-39, 32, 32)
        logo.setPixmap(self.windowIcon().pixmap(32, 32))
        self.ferry = Ferry(self)
        self.ferry.arrived.connect(self.toggle_language)
        self.set_language(self.settings.value("language", "tr"))

    def toggle_language(self):
        self.set_language("en" if self.language == "tr" else "tr")
        self.settings.setValue("language", self.language)
        self.settings.sync()

    def set_language(self, language):
        self.language = "en" if language == "en" else "tr"
        turkish = self.language == "tr"
        self.info = TURKISH if turkish else ENGLISH
        self.setWindowTitle("PythonCity • " + ("Sahil Mahallesi" if turkish else "Waterfront"))
        self.ferry.set_destination(turkish)
        self.select(self.selected)

    def animate(self):
        self.tick = (self.tick + 1) % 8
        self.update()

    def select(self, key):
        self.selected = key
        self.setCursor(Qt.PointingHandCursor if key else Qt.ArrowCursor)
        if key:
            name, detail = self.info[key]
            self.hint.setText(f"<b>{key} · {name}</b>　 {detail}")
        else:
            hint = ("1–8 · Mekânlar　 Tab · Gez　 Enter · Aç　 Vapur veya Ctrl+L · Dil değiştir"
                    if self.language == "tr" else
                    "1–8 · Places　 Tab · Browse　 Enter · Open　 Ferry or Ctrl+L · Switch language")
            self.hint.setText(f"<b>PythonCity</b>　 {hint}")
        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.scale(self.scale, self.scale)
        painter.drawPixmap(0, 0, self.art.image)
        for i in range(3):
            painter.fillRect(236+i*4, 125-(self.tick+i*3)%8, 1, 2, QColor(PAPER))
        for key, x, y in LOTS:
            lift = 4 if self.selected == key else 0
            painter.drawPixmap(x-56, y-80-lift, self.art.sprites[key])
        self.ferry.passengers(painter)
        painter.resetTransform()
        painter.setFont(QFont("Segoe UI", 10, QFont.Bold))
        for key, x, y in LOTS:
            if key == self.selected:
                text = self.info[key][0]
                width = painter.fontMetrics().horizontalAdvance(text) + 24
                box = QRect(round(x*self.scale)-width//2, round((y+19)*self.scale)-12, width, 27)
                painter.fillRect(box, QColor(INK))
                painter.fillRect(box.adjusted(2, 2, -2, -2), QColor(PAPER))
                painter.setPen(QColor(INK))
                painter.drawText(box, Qt.AlignCenter, text)
            else:
                box = QRect(round(x*self.scale)-10, round((y+20)*self.scale)-10, 20, 20)
                painter.fillRect(box, QColor(INK))
                painter.setPen(QColor(PAPER))
                painter.drawText(box, Qt.AlignCenter, key)

    def hit(self, point):
        for key, x, y in reversed(LOTS):
            dx, dy = int(point.x()/self.scale)-x, int(point.y()/self.scale)-y
            if abs(dx) <= 11 and 13 <= dy <= 26:
                return key
            if abs(dx) <= 43 and -78 <= dy <= 20:
                if self.art.sprites[key].toImage().pixelColor(dx+56, dy+80).alpha():
                    return key
        return None

    def mouseMoveEvent(self, event):
        self.select(self.hit(event.pos()))

    def leaveEvent(self, event):
        self.select(None)

    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            self.open_place(self.hit(event.pos()))

    def focusNextPrevChild(self, forward):
        keys = list(self.info)
        current = keys.index(self.selected) if self.selected else (-1 if forward else 0)
        self.select(keys[(current + (1 if forward else -1)) % len(keys)])
        return True

    def keyPressEvent(self, event):
        if event.text() in self.info:
            self.open_place(event.text())
        elif event.key() in (Qt.Key_Return, Qt.Key_Enter):
            self.open_place(self.selected)
        elif event.key() == Qt.Key_Escape:
            self.close()

    def open_place(self, key):
        if key:
            if not self.ferry.isEnabled():
                self.ferry.voyage.setCurrentTime(self.ferry.DURATION)
            self.timer.stop()
            dialog = Console(self, key)
            dialog.exec_()
            dialog.deleteLater()
            self.timer.start()


def launch(root, places):
    if sys.platform == "win32":
        import ctypes
        ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID("PythonCity.Desktop")
    app = QApplication(sys.argv)
    app.setWindowIcon(QIcon(str(Path(__file__).with_name("pythoncity.ico"))))
    window = City(root, places)
    window.show()
    return app.exec_()
