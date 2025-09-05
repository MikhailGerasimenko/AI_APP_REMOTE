# Screen Q&A (macOS)

Инструмент, который выделяет область экрана, распознаёт текст (OCR), извлекает вопросы и отвечает на них через LLM (OpenAI или Ollama).

## Возможности
- Выделение произвольной области экрана
- OCR (RapidOCR, поддержка кириллицы)
- Извлечение вопросов из текста
- Ответы через OpenAI API или локально через Ollama
- Небольшое окно с ответами поверх остальных окон

## Требования
- macOS 12+
- Python 3.10+
- Разрешение на захват экрана: System Settings → Privacy & Security → Screen Recording → включить для вашего интерпретатора Python/IDE.

## Установка
```bash
cd /Users/mixa-root/Desktop/wifi_cracker
python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
```

### OpenAI (опционально)
- Установите переменную окружения `OPENAI_API_KEY`.
```bash
export OPENAI_API_KEY=sk-...  # добавьте в ~/.zshrc
```

### Ollama (опционально)
- Установите Ollama (`brew install ollama`) и запустите `ollama serve`.
- Загрузите модель, например:
```bash
ollama pull llama3.1:8b
```

## Запуск
Одноразовый прогон (выделить область → OCR → вопросы → ответы):
```bash
python -m screen_qa.main --backend openai --model gpt-4o-mini
# или локально
python -m screen_qa.main --backend ollama --model llama3.1:8b
```

Параметры:
- `--backend` — `openai` или `ollama`
- `--model` — имя модели бэкенда
- `--lang` — язык подсказок для LLM (по умолчанию `ru`)

## Примечания
- При первом запуске macOS может спросить доступ к экрану.
- RapidOCR использует onnxruntime, который поддерживается на Apple Silicon.
- Если OCR даёт низкое качество, попробуйте увеличить регион, повысить масштаб/контраст страницы, либо использовать тёмную тему. 