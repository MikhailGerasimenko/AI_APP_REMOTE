from __future__ import annotations

from typing import Optional, Tuple

from PySide6.QtCore import QPoint, QRect, Qt
from PySide6.QtGui import QGuiApplication, QPainter, QPen, QColor
from PySide6.QtWidgets import QApplication, QDialog


class SelectionOverlay(QDialog):
    def __init__(self) -> None:
        super().__init__(None)
        self.setWindowFlags(
            Qt.WindowStaysOnTopHint | Qt.FramelessWindowHint | Qt.Tool
        )
        self.setWindowState(self.windowState() | Qt.WindowFullScreen)
        self.setAttribute(Qt.WA_TranslucentBackground, True)
        self.setCursor(Qt.CrossCursor)

        self._origin: Optional[QPoint] = None
        self._current: Optional[QPoint] = None
        self._selection: Optional[QRect] = None

        # На многомониторных системах растягиваемся на объединённую геометрию
        geo = self._virtual_geometry()
        self.setGeometry(geo)

    def _virtual_geometry(self) -> QRect:
        result: Optional[QRect] = None
        for screen in QGuiApplication.screens():
            if result is None:
                result = screen.geometry()
            else:
                result = result.united(screen.geometry())
        return result or QGuiApplication.primaryScreen().geometry()

    def mousePressEvent(self, event) -> None:  # type: ignore[override]
        if event.button() == Qt.LeftButton:
            self._origin = event.globalPosition().toPoint()
            self._current = self._origin
            self._selection = QRect(self._origin, self._current)
            self.update()
        elif event.button() == Qt.RightButton:
            self.reject()

    def mouseMoveEvent(self, event) -> None:  # type: ignore[override]
        if self._origin is not None:
            self._current = event.globalPosition().toPoint()
            self._selection = QRect(self._origin, self._current).normalized()
            self.update()

    def mouseReleaseEvent(self, event) -> None:  # type: ignore[override]
        if event.button() == Qt.LeftButton and self._selection is not None:
            if self._selection.width() > 3 and self._selection.height() > 3:
                self.accept()
            else:
                self.reject()

    def paintEvent(self, event) -> None:  # type: ignore[override]
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)

        # Полупрозрачная дымка
        painter.fillRect(self.rect(), QColor(0, 0, 0, 80))

        # Прозрачное окно выделения
        if self._selection is not None:
            painter.setCompositionMode(QPainter.CompositionMode_Clear)
            painter.fillRect(self._selection, Qt.transparent)
            painter.setCompositionMode(QPainter.CompositionMode_SourceOver)

            # Рамка
            pen = QPen(QColor(0, 180, 255), 2)
            painter.setPen(pen)
            painter.drawRect(self._selection)

    @property
    def selection(self) -> Optional[QRect]:
        return self._selection


def select_region() -> Optional[Tuple[int, int, int, int]]:
    app = QApplication.instance() or QApplication([])
    dlg = SelectionOverlay()
    result = dlg.exec()
    if result == QDialog.Accepted and dlg.selection is not None:
        rect = dlg.selection
        return rect.x(), rect.y(), rect.width(), rect.height()
    return None 