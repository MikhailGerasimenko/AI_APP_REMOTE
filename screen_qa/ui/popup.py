from __future__ import annotations

from typing import List, Tuple

from PySide6.QtCore import Qt
from PySide6.QtGui import QClipboard
from PySide6.QtWidgets import (
    QDialog,
    QVBoxLayout,
    QTextEdit,
    QPushButton,
    QHBoxLayout,
)


class AnswersPopup(QDialog):
    def __init__(self, pairs: List[Tuple[str, str]]) -> None:
        super().__init__()
        self.setWindowTitle("Ответы на вопросы")
        self.setWindowFlag(Qt.WindowStaysOnTopHint, True)
        self.setWindowOpacity(0.92)
        self.setWindowFlag(Qt.Tool, True)
        self.resize(720, 520)

        layout = QVBoxLayout(self)

        self.text = QTextEdit(self)
        self.text.setReadOnly(True)
        self.text.setPlaceholderText("Здесь появятся ответы...")
        layout.addWidget(self.text)

        btns = QHBoxLayout()
        self.copy_btn = QPushButton("Копировать всё", self)
        self.close_btn = QPushButton("Закрыть", self)
        btns.addWidget(self.copy_btn)
        btns.addStretch(1)
        btns.addWidget(self.close_btn)
        layout.addLayout(btns)

        self.copy_btn.clicked.connect(self.copy_all)
        self.close_btn.clicked.connect(self.accept)

        self._populate(pairs)

    def _populate(self, pairs: List[Tuple[str, str]]) -> None:
        blocks = []
        for i, (q, a) in enumerate(pairs, start=1):
            blocks.append(f"Q{i}: {q}\nA{i}: {a}")
        self.text.setPlainText("\n\n".join(blocks))

    def copy_all(self) -> None:
        cb: QClipboard = self.clipboard()  # type: ignore[attr-defined]
        cb = self.parent().clipboard() if self.parent() else self.clipboard()  # fallback
        self.text.selectAll()
        self.text.copy() 