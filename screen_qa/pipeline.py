from __future__ import annotations

from typing import List, Optional, Tuple

from PIL import Image

from .capture import capture_region
from .ocr import OcrEngine
from .questions import extract_questions
from .llm_openai import OpenAIBackend
from .llm_ollama import OllamaBackend
from .ui.popup import AnswersPopup


def run_pipeline_once(
    region: Tuple[int, int, int, int],
    backend_name: str = "openai",
    model_name: Optional[str] = None,
    lang: str = "ru",
) -> bool:
    try:
        # 1) Захват экрана
        image = capture_region(region)

        # 2) OCR
        ocr = OcrEngine()
        text = ocr.recognize(image)
        if not text.strip():
            pairs = [("Текст не распознан", "Попробуйте выделить больший контрастный участок.")]
            popup = AnswersPopup(pairs)
            popup.exec()
            return True

        # 3) Извлечь вопросы
        questions = extract_questions(text, lang=lang)
        if not questions:
            questions = [text.strip()[:500]]  # fallback: спросим LLM резюмировать/ответить

        # 4) LLM ответы
        if backend_name == "openai":
            backend = OpenAIBackend(model=model_name)
        elif backend_name == "ollama":
            backend = OllamaBackend(model=model_name)
        else:
            raise ValueError(f"Неизвестный backend: {backend_name}")

        answers = backend.answer_batch(questions, lang=lang)
        pairs = list(zip(questions, answers))

        # 5) Показать ответы
        popup = AnswersPopup(pairs)
        popup.exec()
        return True
    except Exception as e:
        popup = AnswersPopup([("Ошибка", str(e))])
        popup.exec()
        return False 