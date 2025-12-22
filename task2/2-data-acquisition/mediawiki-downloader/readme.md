# MediaWiki Downloader for Nichijou Knowledge Base

Инструмент для автоматического сбора и очистки текстов из Nichijou Fandom Wiki для последующего использования в RAG-боте.

## Содержимое директории

- [Dockerfile](Dockerfile) - Окружение Python 3.13 для запуска скрипта.
- [compose.yml](compose.yml) - Настройка Docker-сервиса с монтированием папки `data`.
- [requirements.txt](requirements.txt) - Зависимости (`requests`, `beautifulsoup4`).
- [main.py](main.py) - Основной скрипт на Python для загрузки и очистки страниц.
- [pages.json](pages.json) - Список названий страниц для скачивания (30+ сущностей).
- [run.sh](run.sh) - Удобный скрипт для запуска через Docker.
- [data/](data/) - Директория со скачанными очищенными `.txt` файлами.

## Как это работает

1. Скрипт читает список страниц из `pages.json`.
2. Для каждой страницы отправляется запрос к MediaWiki API (`action=parse`).
3. Полученный HTML очищается от:
    - Инфобоксов и таблиц.
    - Навигационных шаблонов и оглавлений.
    - Служебных уведомлений Википедии (плашки стабов и т.д.).
    - Сносок и ссылок [править].
4. Чистый текст сохраняется в `data/<Название_страницы>.txt`.

## Запуск

```bash
$ ./run.sh
[+] Building 2.2s (12/12) FINISHED
 => [internal] load local bake definitions                                                                         0.0s  
 => => reading from stdin 684B                                                                                     0.0s  
 => [internal] load build definition from Dockerfile                                                               0.0s  
 => => transferring dockerfile: 298B                                                                               0.0s  
 => [internal] load metadata for docker.io/library/python:3.13-slim                                                1.8s  
 => [internal] load .dockerignore                                                                                  0.0s  
 => => transferring context: 2B                                                                                    0.0s  
 => [1/5] FROM docker.io/library/python:3.13-slim@sha256:baf66684c5fcafbda38a54b227ee30ec41e40af1e4073edee3a7110a  0.0s  
 => [internal] load build context                                                                                  0.0s  
 => => transferring context: 325.08kB                                                                              0.0s  
 => CACHED [2/5] WORKDIR /app                                                                                      0.0s  
 => CACHED [3/5] COPY requirements.txt /app/requirements.txt                                                       0.0s  
 => CACHED [4/5] RUN pip install --no-cache-dir -r /app/requirements.txt                                           0.0s  
 => [5/5] COPY . /app                                                                                              0.0s  
 => exporting to image                                                                                             0.0s  
 => => exporting layers                                                                                            0.0s  
 => => writing image sha256:c248991cd04f77a7d40d47d66c946f21a9edc53f48e2b6dbdbc2e0247826089b                       0.0s  
 => => naming to docker.io/library/mediawiki-downloader-main                                                       0.0s  
 => resolving provenance for metadata file                                                                         0.0s 
 Начинаем загрузку 57 страниц...
[1/57] Загружаем: Nano Shinonome... Готово.
[2/57] Загружаем: Yuuko Aioi... Готово.
[3/57] Загружаем: Mio Naganohara... Готово.
[4/57] Загружаем: Mai Minakami... Готово.
[5/57] Загружаем: Hakase... Готово.
[6/57] Загружаем: Sakamoto... Готово.
[7/57] Загружаем: Nichijou Manga Volume 1... Готово.
[8/57] Загружаем: Nichijou Manga Volume 2... Готово.
[9/57] Загружаем: Nichijou Manga Volume 3... Готово.
[10/57] Загружаем: Nichijou Manga Volume 4... Готово.
[11/57] Загружаем: Nichijou Manga Volume 5... Готово.
[12/57] Загружаем: Nichijou Manga Volume 6... Готово.
[13/57] Загружаем: Nichijou Manga Volume 7... Готово.
[14/57] Загружаем: Nichijou Manga Volume 8... Готово.
[15/57] Загружаем: Nichijou Manga Volume 9... Готово.
[16/57] Загружаем: Nichijou Manga Volume 10... Готово.
[17/57] Загружаем: Nichijou Manga Volume 11... Готово.
[18/57] Загружаем: Nichijou Episode 0... Готово.
[19/57] Загружаем: Nichijou Episode 1... Готово.
[20/57] Загружаем: Nichijou Episode 2... Готово.
[21/57] Загружаем: Nichijou Episode 3... Готово.
[22/57] Загружаем: Nichijou Episode 4... Готово.
[23/57] Загружаем: Nichijou Episode 5... Готово.
[24/57] Загружаем: Nichijou Episode 6... Готово.
[25/57] Загружаем: Nichijou Episode 7... Готово.
[26/57] Загружаем: Nichijou Episode 8... Готово.
[27/57] Загружаем: Nichijou Episode 9... Готово.
[28/57] Загружаем: Nichijou Episode 10... Готово.
[29/57] Загружаем: Nichijou Episode 11... Готово.
[30/57] Загружаем: Nichijou Episode 12... Готово.
[31/57] Загружаем: Nichijou Episode 13... Готово.
[32/57] Загружаем: Nichijou Episode 14... Готово.
[33/57] Загружаем: Nichijou Episode 15... Готово.
[34/57] Загружаем: Nichijou Episode 16... Готово.
[35/57] Загружаем: Nichijou Episode 17... Готово.
[36/57] Загружаем: Nichijou Episode 18... Готово.
[37/57] Загружаем: Nichijou Episode 19... Готово.
[38/57] Загружаем: Nichijou Episode 20... Готово.
[39/57] Загружаем: Nichijou Episode 21... Готово.
[40/57] Загружаем: Nichijou Episode 22... Готово.
[41/57] Загружаем: Nichijou Episode 23... Готово.
[42/57] Загружаем: Nichijou Episode 24... Готово.
[43/57] Загружаем: Nichijou Episode 25... Готово.
[44/57] Загружаем: Nichijou Episode 26... Готово.
[45/57] Загружаем: Shinonome Lab... Готово.
[46/57] Загружаем: Tokisadame Highschool... Готово.
[47/57] Загружаем: Fey Kingdom... Готово.
[48/57] Загружаем: Principal Shinonome... Готово.
[49/57] Загружаем: Biscuit 2... Готово.
[50/57] Загружаем: Misato Tachibana... Готово.
[51/57] Загружаем: Koujirou Sasahara... Готово.
[52/57] Загружаем: Yoshino Naganohara... Готово.
[53/57] Загружаем: Helvetica Standard... Готово.
[54/57] Загружаем: Izumi Sakurai... Готово.
[55/57] Загружаем: Manabu Takasaki... Готово.
[56/57] Загружаем: Kana Nakamura... Готово.
[57/57] Загружаем: Tsuyoshi Nakanojou... Готово.
```

Результаты появятся в папке `data/`.
