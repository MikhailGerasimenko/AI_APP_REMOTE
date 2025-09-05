from __future__ import annotations

from typing import Optional, Tuple

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QPushButton,
    QLabel,
    QApplication,
)

from .overlay import select_region
from ..pipeline import run_pipeline_once


class MainWindow(QWidget):
    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("Screen Q&A")
        self.resize(420, 220)

        layout = QVBoxLayout(self)

        self.info = QLabel("Нажмите кнопку, затем выделите область экрана с вопросами.")
        self.info.setWordWrap(True)
        layout.addWidget(self.info)

        self.start_btn = QPushButton("Начать захват", self)
        layout.addWidget(self.start_btn)

        self.status = QLabel("Готово")
        layout.addWidget(self.status)

        self.start_btn.clicked.connect(self.on_start)

    def on_start(self) -> None:
        self.status.setText("Ожидание выделения области…")
        region = select_region()
        if region is None:
            self.status.setText("Отменено")
            return
        self.status.setText("Обработка…")
        ok = run_pipeline_once(region=region)
        self.status.setText("Готово" if ok else "Ошибка")


def run_gui_app() -> int:
    app = QApplication.instance() or QApplication([])
    w = MainWindow()
    w.show()
    return app.exec() 