from __future__ import annotations

from typing import List, Optional

import requests


class OllamaBackend:
    def __init__(self, model: Optional[str] = None, endpoint: str = "http://localhost:11434") -> None:
        self.model = model or "llama3.1:8b"
        self.endpoint = endpoint.rstrip("/")

    def answer_batch(self, questions: List[str], lang: str = "ru") -> List[str]:
        if not questions:
            return []
        system = (
            "Ты кратко и точно отвечаешь на вопросы пользователя на заданном языке. "
            "Отвечай на языке: " + ("русский" if lang == "ru" else "english") + "."
        )
        user = "\n".join(f"Q{i+1}: {q}" for i, q in enumerate(questions))
        payload = {
            "model": self.model,
            "system": system,
            "prompt": user,
            "stream": False,
        }
        r = requests.post(f"{self.endpoint}/api/generate", json=payload, timeout=120)
        r.raise_for_status()
        text = r.json().get("response", "")

        answers: List[str] = []
        for line in text.splitlines():
            line = line.strip()
            if not line:
                continue
            line = line.lstrip("-• ")
            line = line.split(":", 1)[-1].strip() if ":" in line[:3] else line
            answers.append(line)
        if len(answers) < len(questions):
            return [text.strip()][: len(questions)] + [""] * (len(questions) - 1)
        return answers[: len(questions)] 