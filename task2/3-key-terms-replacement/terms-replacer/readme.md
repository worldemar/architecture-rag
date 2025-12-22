# Terms Replacer: Трансформация базы знаний

Инструмент для глубокой очистки и замены ключевых терминов в собранных данных. Он превращает сырые тексты из Fandom Wiki в структурированную "корпоративную" базу знаний QuantumForge Software.

## Содержимое директории

- [Dockerfile](Dockerfile) - Окружение Python 3.13 для запуска процессора.
- [compose.yml](compose.yml) - Настройка Docker с монтированием входных данных (`mediawiki-downloader/data`) и выходной директории (`knowledge-base`).
- [requirements.txt](requirements.txt) - Зависимости (используются только стандартные библиотеки и `re`).
- [main.py](main.py) - Основной скрипт трансформации.
- [replacements.json](replacements.json) - Словарь замен (легенда подмены терминов).
- [run.sh](run.sh) - Скрипт для запуска процесса в Docker.

## Как это работает

1. **Глубокая очистка**: Скрипт удаляет остаточный шум MediaWiki (заголовки "Age", "Birthday", "Japanese VA", артефакты сносок и служебные уведомления).
2. **Умная замена (Longest Match First)**: Термины из `replacements.json` сортируются по длине. Это гарантирует, что "Nano Shinonome" будет заменено целиком на "Unit N-42", а не превратится в "Unit N-42 Shinonome".
3. **Регулярные выражения**: Замена производится с учетом границ слов (`\b`) и без учета регистра (`IGNORECASE`), что позволяет корректно обрабатывать "nano", "NANO" или "Nano's".
4. **Трансформация имен файлов**: Скрипт переименовывает сами файлы согласно словарю (например, `Mio Naganohara.txt` -> `Senior Dev.txt`).
5. **Фильтрация стаффа**: Имена авторов и метаданные производства (Arawi Keiichi, Naoko Yamada и др.) удаляются автоматически.

## Запуск и результат

```
$ ./run.sh                                                                                                            
[+] Building 1.9s (12/12) FINISHED                                                                                    
 => [internal] load local bake definitions                                                                         0.0
 => => reading from stdin 670B                                                                                     0.0
 => [internal] load build definition from Dockerfile                                                               0.0
 => => transferring dockerfile: 298B                                                                               0.0
 => [internal] load metadata for docker.io/library/python:3.13-slim                                                1.4
 => [internal] load .dockerignore                                                                                  0.0
 => => transferring context: 2B                                                                                    0.0
 => [1/5] FROM docker.io/library/python:3.13-slim@sha256:baf66684c5fcafbda38a54b227ee30ec41e40af1e4073edee3a7110a  0.0
 => [internal] load build context                                                                                  0.1
 => => transferring context: 1.07MB                                                                                0.1
 => CACHED [2/5] WORKDIR /app                                                                                      0.0
 => CACHED [3/5] COPY requirements.txt /app/requirements.txt                                                       0.0
 => CACHED [4/5] RUN pip install --no-cache-dir -r /app/requirements.txt                                           0.0
 => [5/5] COPY . /app                                                                                              0.0
 => exporting to image                                                                                             0.1
 => => exporting layers                                                                                            0.0
 => => writing image sha256:15a9d75e5fa25d2bf99b3ed65b873ed21372e2877b2f00f27eff0f2f4c8cc9ee                       0.0
 => => naming to docker.io/library/terms-replacer-main                                                             0.0
 => resolving provenance for metadata file                                                                         0.0
Начинаем обработку 57 файлов с глубокой очисткой...                                                                   
[1/57] Biscuit 2.txt -> Prototype B-2.txt                                                                             
[2/57] Fey Kingdom.txt -> Legacy Subsystem.txt                                                                        
[3/57] Hakase.txt -> Root Architect.txt                                                                               
[4/57] Helvetica Standard.txt -> System Routine.txt                                                                   
[5/57] Izumi Sakurai.txt -> Compliance Officer.txt                                                                    
[6/57] Kana Nakamura.txt -> Rival Architect.txt                                                                       
[7/57] Koujirou Sasahara.txt -> Product Manager.txt                                                                   
[8/57] Mai Minakami.txt -> Security Auditor.txt                                                                       
[9/57] Manabu Takasaki.txt -> Safety Engineer.txt                                                                     
[10/57] Mio Naganohara.txt -> Senior Dev.txt                                                                          
[11/57] Misato Tachibana.txt -> QA Lead.txt                                                                           
[12/57] Nano Shinonome.txt -> Unit N-42.txt                                                                           
[13/57] Nichijou Episode 0.txt -> Incident Report # 0.txt                                                             
[14/57] Nichijou Episode 1.txt -> Incident Report # 1.txt                                                             
[15/57] Nichijou Episode 10.txt -> Incident Report # 10.txt                                                           
[16/57] Nichijou Episode 11.txt -> Incident Report # 11.txt                                                           
[17/57] Nichijou Episode 12.txt -> Incident Report # 12.txt                                                           
[18/57] Nichijou Episode 13.txt -> Incident Report # 13.txt                                                           
[19/57] Nichijou Episode 14.txt -> Incident Report # 14.txt                                                           
[20/57] Nichijou Episode 15.txt -> Incident Report # 15.txt                                                           
[21/57] Nichijou Episode 16.txt -> Incident Report # 16.txt                                                           
[22/57] Nichijou Episode 17.txt -> Incident Report # 17.txt                                                           
[23/57] Nichijou Episode 18.txt -> Incident Report # 18.txt                                                           
[24/57] Nichijou Episode 19.txt -> Incident Report # 19.txt                                                           
[25/57] Nichijou Episode 2.txt -> Incident Report # 2.txt                                                             
[26/57] Nichijou Episode 20.txt -> Incident Report # 20.txt                                                           
[27/57] Nichijou Episode 21.txt -> Incident Report # 21.txt                                                           
[28/57] Nichijou Episode 22.txt -> Incident Report # 22.txt                                                           
[29/57] Nichijou Episode 23.txt -> Incident Report # 23.txt                                                           
[30/57] Nichijou Episode 24.txt -> Incident Report # 24.txt                                                           
[31/57] Nichijou Episode 25.txt -> Incident Report # 25.txt                                                           
[32/57] Nichijou Episode 26.txt -> Incident Report # 26.txt                                                           
[33/57] Nichijou Episode 3.txt -> Incident Report # 3.txt                                                             
[34/57] Nichijou Episode 4.txt -> Incident Report # 4.txt                                                             
[35/57] Nichijou Episode 5.txt -> Incident Report # 5.txt                                                             
[36/57] Nichijou Episode 6.txt -> Incident Report # 6.txt                                                             
[37/57] Nichijou Episode 7.txt -> Incident Report # 7.txt                                                             
[38/57] Nichijou Episode 8.txt -> Incident Report # 8.txt                                                             
[39/57] Nichijou Episode 9.txt -> Incident Report # 9.txt                                                             
[40/57] Nichijou Manga Volume 1.txt -> Architecture Log v 1.txt                                                       
[41/57] Nichijou Manga Volume 10.txt -> Architecture Log v 10.txt                                                     
[42/57] Nichijou Manga Volume 11.txt -> Architecture Log v 11.txt                                                     
[43/57] Nichijou Manga Volume 2.txt -> Architecture Log v 2.txt                                                       
[44/57] Nichijou Manga Volume 3.txt -> Architecture Log v 3.txt                                                       
[45/57] Nichijou Manga Volume 4.txt -> Architecture Log v 4.txt                                                       
[46/57] Nichijou Manga Volume 5.txt -> Architecture Log v 5.txt                                                       
[47/57] Nichijou Manga Volume 6.txt -> Architecture Log v 6.txt                                                       
[48/57] Nichijou Manga Volume 7.txt -> Architecture Log v 7.txt                                                       
[49/57] Nichijou Manga Volume 8.txt -> Architecture Log v 8.txt                                                       
[50/57] Nichijou Manga Volume 9.txt -> Architecture Log v 9.txt                                                       
[51/57] Principal Shinonome.txt -> Founding CEO.txt                                                                   
[52/57] Sakamoto.txt -> S.A.K.A.M.O.T.O..txt                                                                          
[53/57] Shinonome Lab.txt -> R&D Cluster.txt                                                                          
[54/57] Tokisadame Highschool.txt -> Core Node.txt                                                                    
[55/57] Tsuyoshi Nakanojou.txt -> Database Admin.txt                                                                  
[56/57] Yoshino Naganohara.txt -> External Consultant.txt                                                             
[57/57] Yuuko Aioi.txt -> Junior Ops.txt                                                                              
```

Результат сохраняется в директории `task2/3-key-terms-replacement/terms-replacer/knowledge-base/`.
