# RAG Bot with Prompting Techniques

Интерактивный RAG-бот, использующий локальную LLM (`Qwen2.5-0.5B-Instruct`) и векторный индекс Chroma DB для ответов на вопросы по закрытой базе знаний QuantumForge OS.

## Содержимое директории

- [Dockerfile](Dockerfile) - Окружение Python 3.11-slim.
- [compose.yml](compose.yml) - Настройка Docker-сервиса. Монтирует **индекс из Задания 3** и настраивает кэш моделей.
- [requirements.txt](requirements.txt) - Зависимости (LangChain, Chroma, Transformers, Torch).
- [main.py](main.py) - Основной код бота. Поддерживает режимы: Raw, Few-shot, Chain-of-thought.
- [run-raw.sh](run-raw.sh) - Запуск "голой" модели без индекса (базовый уровень).
- [run-fewshot.sh](run-fewshot.sh) - Запуск с примерами в промпте.
- [run-cot.sh](run-cot.sh) - Запуск с принудительным выводом цепочки рассуждений.


## Запуск

Логи запуска в разных режимах находятся тут:

- [log-raw.txt](log-raw.txt)
- [log-fewshot.txt](log-fewshot.txt)
- [log-chain-of-thought.txt](log-chain-of-thought.txt)

Для выхода из бота нажмите `Ctrl+C`