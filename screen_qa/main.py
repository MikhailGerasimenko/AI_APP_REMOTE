from __future__ import annotations

import argparse
import os
import sys
from typing import Optional

from PySide6.QtWidgets import QApplication

from .ui.overlay import select_region
from .pipeline import run_pipeline_once


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Screen Q&A: выделение области, OCR, вопросы и ответы")
    parser.add_argument("--backend", choices=["openai", "ollama"], default="openai")
    parser.add_argument("--model", required=False, default=None, help="Имя модели (например gpt-4o-mini или llama3.1:8b)")
    parser.add_argument("--lang", choices=["ru", "en"], default="ru", help="Язык ответов и подсказок")
    return parser.parse_args()


def main() -> int:
    args = parse_args()

    app = QApplication.instance() or QApplication(sys.argv)

    region = select_region()
    if region is None:
        print("Отменено пользователем.")
        return 1

    backend_name: str = args.backend
    model_name: Optional[str] = args.model
    lang: str = args.lang

    ok = run_pipeline_once(region=region, backend_name=backend_name, model_name=model_name, lang=lang)
    if not ok:
        return 2

    return 0


if __name__ == "__main__":
    raise SystemExit(main()) 