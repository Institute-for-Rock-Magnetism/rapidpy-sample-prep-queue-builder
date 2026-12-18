import unittest
from pathlib import Path
import sys

from PySide6 import QtWidgets

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from sample_prep_queue_builder import app
from rapidpy_common.glass import apply_glassmorphism_theme
from rapidpy_common.widgets import PathEdit


class LayoutTests(unittest.TestCase):
    def test_minimum_size(self):
        qt = QtWidgets.QApplication.instance() or QtWidgets.QApplication([])
        apply_glassmorphism_theme(qt)
        window = app.MainWindow()
        self.addCleanup(window.deleteLater)
        self.addCleanup(window.hide)
        window.show()
        qt.processEvents()
        window.resize(window.minimumSize())
        qt.processEvents()
        for label in window.findChildren(QtWidgets.QLabel, "hint"):
            if label.wordWrap():
                self.assertGreaterEqual(label.height(), label.heightForWidth(label.width()))
            else:
                self.assertGreaterEqual(label.width(), label.fontMetrics().horizontalAdvance(label.text()))
        self.assertIsInstance(window.output_dir, PathEdit)
