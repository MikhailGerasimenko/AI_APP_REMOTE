from __future__ import annotations

from typing import List, Tuple

from PIL import Image

try:
    from rapidocr_onnxruntime import RapidOCR  # type: ignore
except Exception:  # pragma: no cover
    RapidOCR = None  # type: ignore


class OcrEngine:
    def __init__(self) -> None:
        if RapidOCR is None:
            raise RuntimeError("RapidOCR недоступен. Убедитесь, что пакет rapidocr-onnxruntime установлен.")
        self._engine = RapidOCR()

    def recognize(self, image: Image.Image) -> str:
        result = self._engine(image)
        # RapidOCR исторически возвращает (res, elapse) или просто res
        if isinstance(result, tuple):
            lines = result[0]
        else:
            lines = result
        texts: List[str] = []
        for item in (lines or []):
            try:
                # item: [box, text, score]
                text = item[1]
            except Exception:
                text = str(item)
            if text:
                texts.append(text)
        return "\n".join(texts) 