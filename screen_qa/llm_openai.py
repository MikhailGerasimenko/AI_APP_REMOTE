from __future__ import annotations

from typing import List, Optional

from openai import OpenAI


class OpenAIBackend:
    def __init__(self, model: Optional[str] = None) -> None:
        self.client = OpenAI()
        self.model = model or "gpt-4o-mini"

    def answer_batch(self, questions: List[str], lang: str = "ru") -> List[str]:
        if not questions:
            return []
        system = (
            "Ты кратко и точно отвечаешь на вопросы пользователя на заданном языке. "
            "Отвечай на языке: " + ("русский" if lang == "ru" else "english") + "."
        )
        user = "\n".join(f"Q{i+1}: {q}" for i, q in enumerate(questions))
        msg = [
            {"role": "system", "content": system},
            {"role": "user", "content": user},
        ]
        resp = self.client.chat.completions.create(model=self.model, messages=msg)
        text = resp.choices[0].message.content or ""
        # Простая пост-обработка: разделение по строкам/номерам
        answers: List[str] = []
        for line in text.splitlines():
            line = line.strip()
            if not line:
                continue
            # удаляем префиксы типа A1:, 1), -
            line = line.lstrip("-• ")
            line = line.split(":", 1)[-1].strip() if ":" in line[:3] else line
            answers.append(line)
        if len(answers) < len(questions):
            # fallback: если модель вернула одну простыню
            return [text.strip()][: len(questions)] + [""] * (len(questions) - 1)
        return answers[: len(questions)] 