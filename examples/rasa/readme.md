# Установка и настройка окружения в docker

## Содержимое директории

- [Dockerfile](Dockerfile) - docker-файл для сборки образа rasa с поддержкой GPU
- [compose.yml](compose.yml) - compose-файл для запуска rasa с пробросом портов, GPU и директории проекта
- [check.sh](check.sh) - проверка докер-образа на целостность, помогает убедиться, что библиотеки и GPU доступны внутри образа
- [rasa.sh](rasa.sh) - выполняет команды rasa (обертка над `docker compose run --rm rasa-gpu ...`)
- [shell.sh](shell.sh) - запускает root-консоль внутри контейнера, полезен для отладки проблем в образе

## Порядок сборки и запуска

1. Соберите образ

    `docker compose build`

2. Проверьте, что образ собрался корректно (особенно удобно если будете менять dockerfile)

    `./check.sh`

    Вывод должен быть примерно таким:

    ```
    [ OK ] nvidia-smi is available in container : /usr/bin/nvidia-smi
    [ OK ] At least one GPU is visible from container : GPU 0: NVIDIA GeForce RTX 3080 Ti Laptop GPU (UUID: GPU-1bc7e7f5-04ee-e0f7-1852-7cf055f7e430)
    [ OK ] Library libcudart.so.11.0 loadable : <CDLL 'libcudart.so.11.0', handle 5cf7ee9f06b0 at 0x7373b36afc10>
    [ OK ] Library libcublas.so.11 loadable : <CDLL 'libcublas.so.11', handle 650abeea2520 at 0x7305bc32bc10>
    [ OK ] Library libcudnn.so.8 loadable : <CDLL 'libcudnn.so.8', handle 5e8876364640 at 0x7c5912b2bc10>
    [ OK ] Library libcufft.so.10 loadable : <CDLL 'libcufft.so.10', handle 5b9af5eed520 at 0x7d36057a3c10>
    [ OK ] Library libcurand.so.10 loadable : <CDLL 'libcurand.so.10', handle 5adc6d18c520 at 0x7888e7483c10>
    [ OK ] Library libcusolver.so.11 loadable : <CDLL 'libcusolver.so.11', handle 57f849ea56b0 at 0x7352e606fc10>
    [ OK ] Library libcusparse.so.11 loadable : <CDLL 'libcusparse.so.11', handle 583f6ce326b0 at 0x726f15613c10>
    [ OK ] Python has TensorFlow available : <module 'tensorflow' from '/opt/venv/lib/python3.10/site-packages/tensorflow/__init__.py'>
    [ OK ] Python TensorFlow detects at least one GPU : [PhysicalDevice(name='/physical_device:GPU:0', device_type='GPU')]
    ```

3. Теперь можно запускать команды rasa, например:

    - `docker compose up rasa-gpu` (запуск сервера на `http://localhost:5005/`)
    - `./rasa.sh init`
    - `./rasa.sh test`
    - `./shell.sh` (root shell для отладки)

    проект rasa будет расположен в директории `project`

# Установка и настройка окружения с помощью venv

## Предварительно установите:

- Python (3.7-3.10): Rasa работает с версиями Python 3.7 и выше, но ниже 3.11.
- pip - менеджер пакетов Python, который будет использоваться для установки Rasa.
- Virtualenv (рекомендуется): использование виртуальной среды для изоляции окружения и зависимостей проекта.

1. Убедитесь, что pip установлен. Выполните команду:
    
    `python -m ensurepip --upgrade`

2. Установите virtualenv, если он ещё не установлен:

    `pip install virtualenv`

3. Создайте виртуальное окружение:

    `python -m venv rasa_env`

4. Активируйте виртуальное окружение:

    `source rasa_env/bin/activate`

## Установка и настройка Rasa

1. Установите Rasa через pip: `pip install rasa`.
2. Установите библиотеку transformers для работы с предобученными LLM-моделями, такими как BERT, GPT: `pip install transformers`.
3. Проверьте, что Rasa и окружение установлено, выполните команду `rasa --version`  
    
    Если установка прошла успешно, то вы увидите похожее:
    ```
    Rasa Version      :         3.6.20
    Minimum Compatible Version: 3.5.0
    Rasa SDK Version  :         3.6.2 
    Python Version    :         3.10.15 
    ```

4. После установки Rasa, инициализируйте новый проект Rasa, который создаст структуру проекта: `rasa init`.

5. Rasa создаст базовый проект с файлами, такими как:

- nlu.yml - этот файл содержит примеры сообщений пользователей и соответствующие им интенты. Он используется для обучения модели распознавания намерений (интентов) и сущностей в сообщениях.
- domain.yml описывает основные компоненты бота: интенты, сущности, ответы, слоты и действия. Этот файл задаёт структуру взаимодействия с ботом.
- config.yml задаёт конфигурацию пайплайна для обработки сообщений, включая токенизаторы, классификаторы и другие компоненты. Здесь также можно указать политики для управления диалогами.
- stories.yml содержит сценарии диалогов (истории), которые представляют последовательности интентов и действий. Эти сценарии используются для обучения модели предсказывать следующий шаг в диалоге.
- rules.ym используется для описания правил - определённых сценариев, которым бот должен строго следовать. Например, всегда отвечать определённым образом на конкретные интенты или всегда завершать диалог в определённых случаях.
- endpoints.yml - этот файл нужен для настройки внешних сервисов и интеграций, таких как подключение к базе данных, вебхуки или кастомные действия. Например, если ваш бот должен взаимодействовать с внешним API.
- credentials.yml нужен для настройки учётных данных и токенов для интеграции с внешними веб-сервисами.

Среда для создания чат-бота готова. 
