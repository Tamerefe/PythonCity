import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from PyQt5.QtCore import QPoint, QSettings
from PyQt5.QtGui import QIcon
from PyQt5.QtWidgets import QApplication


ROOT = Path(__file__).resolve().parents[1]
with patch.object(sys, "path", [str(ROOT / "Main"), *sys.path]):
    from city import City, LOTS
    from main import PLACES


class CityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with patch.dict(os.environ, QT_QPA_PLATFORM="offscreen"):
            cls.app = QApplication.instance() or QApplication([])

    def test_map_and_language_crossing(self):
        with tempfile.TemporaryDirectory() as directory:
            path = str(Path(directory) / "settings.ini")
            with patch("city.QSettings", side_effect=lambda *args: QSettings(path, QSettings.IniFormat)):
                city = City(ROOT, PLACES)
                self.assertFalse(QIcon(str(ROOT / "Main/pythoncity.ico")).pixmap(32).isNull())
                self.assertEqual(set(city.info), set(PLACES))
                for key, x, y in LOTS:
                    point = QPoint(round(x * city.scale), round((y - 15) * city.scale))
                    self.assertEqual(city.hit(point), key)
                self.assertFalse(city.grab().isNull())
                ferry = city.ferry
                ferry.click()
                self.assertEqual(city.language, "tr")
                ferry.voyage.setCurrentTime(ferry.APPROACH)
                self.assertEqual(city.language, "en")
                ferry.voyage.setCurrentTime(ferry.DURATION)
                self.assertTrue(ferry.isEnabled())
                self.assertEqual(City(ROOT, PLACES).language, "en")
                city.close()
