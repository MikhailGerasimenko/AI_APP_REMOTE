from __future__ import annotations

import re
from typing import List


QUESTION_WORDS = {
    "ru": [
        "кто", "что", "какой", "какая", "какие", "каков", "где", "когда",
        "почему", "зачем", "как", "сколько", "чем", "кому", "чь", "чего",
    ],
    "en": [
        "who", "what", "which", "where", "when", "why", "how", "how many", "how much",
    ],
}


def normalize(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def split_sentences(text: str) -> List[str]:
    # Простая сегментация по знакам вопроса и точкам/переводам строк
    parts = re.split(r"(?<=[\?\.!])\s+|\n+", text)
    return [p.strip() for p in parts if p and p.strip()]


def looks_like_question(sent: str, lang: str) -> bool:
    s = sent.strip()
    if not s:
        return False
    if "?" in s:
        return True
    first = s.lower().split()[0] if s.split() else ""
    for w in QUESTION_WORDS.get(lang, []):
        if first == w or s.lower().startswith(w + " "):
            return True
    return False


def extract_questions(text: str, lang: str = "ru") -> List[str]:
    candidates = split_sentences(text)
    qs = [normalize(s) for s in candidates if looks_like_question(s, lang)]
    seen = set()
    uniq: List[str] = []
    for q in qs:
        if q not in seen:
            uniq.append(q)
            seen.add(q)
    return uniq 