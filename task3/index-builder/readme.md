# Index Builder for RAG Bot

Инструмент для создания векторного индекса базы знаний с использованием LangChain и Chroma DB.

## Содержимое директории

- [Dockerfile](Dockerfile) - Окружение Python 3.13.
- [compose.yml](compose.yml) - Настройка Docker-сервиса с монтированием базы знаний и папки для индекса.
- [requirements.txt](requirements.txt) - Зависимости (`langchain`, `langchain-chroma`, `chromadb`, `sentence-transformers`).
- [main.py](main.py) - Скрипт для загрузки текстов, разделения на чанки и генерации векторного индекса.
- [build.sh](build.sh) - Скрипт для запуска индексации.
- [query.sh](query.sh) - Скрипт для выполнения тестовых запросов.
- [index/](index/) - Директория для сохранения базы данных Chroma и статистики.

## Используемые технологии

- **Модель эмбеддингов**: `sentence-transformers/all-MiniLM-L6-v2` (384 измерения).
- **Векторная БД**: Chroma DB.
- **Разделение текста**: `RecursiveCharacterTextSplitter` (chunk_size: 1000, overlap: 100).

## Как это работает

1. Скрипт загружает все `.txt` файлы из `/app/knowledge-base` (монтируется из результатов задания 2).
2. Тексты разбиваются на смысловые чанки.
3. Для каждого чанка генерируется векторное представление (эмбеддинг).
4. Создается и сохраняется локально база данных Chroma для быстрого семантического поиска.
5. В конце выполняется тестовый запрос для проверки качества поиска.

## Запуск

```
$ ./build.sh                                                                                                            
[+] Building 5.7s (12/12) FINISHED                                                                                      
 => [internal] load local bake definitions                                                                         0.0s 
 => => reading from stdin 616B                                                                                     0.0s 
 => [internal] load build definition from Dockerfile                                                               0.0s 
 => => transferring dockerfile: 305B                                                                               0.0s 
 => [internal] load metadata for docker.io/library/python:3.13-slim                                                1.6s 
 => [internal] load .dockerignore                                                                                  0.0s 
 => => transferring context: 2B                                                                                    0.0s 
 => [1/5] FROM docker.io/library/python:3.13-slim@sha256:baf66684c5fcafbda38a54b227ee30ec41e40af1e4073edee3a7110a  0.0s 
 => [internal] load build context                                                                                  3.0s 
 => => transferring context: 106.10MB                                                                              3.0s 
 => CACHED [2/5] WORKDIR /app                                                                                      0.0s 
 => CACHED [3/5] COPY requirements.txt /app/requirements.txt                                                       0.0s 
 => CACHED [4/5] RUN pip install --no-cache-dir -r /app/requirements.txt                                           0.0s 
 => [5/5] COPY . /app                                                                                              0.4s 
 => exporting to image                                                                                             0.2s 
 => => exporting layers                                                                                            0.2s 
 => => writing image sha256:4aae87349b4e054f37865afc0d7b8c457c3f393c6ceb66d8e479dc398bb76a59                       0.0s 
 => => naming to docker.io/library/index-builder-main                                                              0.0s 
 => resolving provenance for metadata file                                                                         0.0s 
Очистка старого индекса в /app/index/chroma_db...                                                                       
Загрузка документов из /app/knowledge-base...                                                                           
Загружено документов: 57                                                                                                
Создано чанков: 1437                                                                                                    
Инициализация модели и индексация в Chroma DB...                                                                        
modules.json: 100%|████████████████████████████████████████████████████████████████████| 349/349 [00:00<00:00, 3.72MB/s]
config_sentence_transformers.json: 100%|███████████████████████████████████████████████| 116/116 [00:00<00:00, 1.33MB/s]
README.md: 10.5kB [00:00, 36.4MB/s]                                                                                     
sentence_bert_config.json: 100%|██████████████████████████████████████████████████████| 53.0/53.0 [00:00<00:00, 461kB/s]
config.json: 100%|█████████████████████████████████████████████████████████████████████| 612/612 [00:00<00:00, 7.90MB/s]
model.safetensors: 100%|███████████████████████████████████████████████████████████| 90.9M/90.9M [00:36<00:00, 2.50MB/s]
tokenizer_config.json: 100%|███████████████████████████████████████████████████████████| 350/350 [00:00<00:00, 2.43MB/s]
vocab.txt: 232kB [00:00, 3.43MB/s]                                                                                      
tokenizer.json: 466kB [00:00, 10.7MB/s]                                                                                 
special_tokens_map.json: 100%|██████████████████████████████████████████████████████████| 112/112 [00:00<00:00, 393kB/s]
config.json: 100%|██████████████████████████████████████████████████████████████████████| 190/190 [00:00<00:00, 748kB/s]
Индексация завершена за 73.33 секунд.                                                                                   
```

Результаты (база данных и статистика) появятся в папке `index/chroma_db/`.

## Запрос

```
$ ./query.sh who created the statue                                                                                     
[+] Building 3.1s (12/12) FINISHED                                                                                      
 => [internal] load local bake definitions                                                                         0.0s 
 => => reading from stdin 616B                                                                                     0.0s 
 => [internal] load build definition from Dockerfile                                                               0.0s 
 => => transferring dockerfile: 305B                                                                               0.0s 
 => [internal] load metadata for docker.io/library/python:3.13-slim                                                2.2s 
 => [internal] load .dockerignore                                                                                  0.0s 
 => => transferring context: 2B                                                                                    0.0s 
 => [1/5] FROM docker.io/library/python:3.13-slim@sha256:baf66684c5fcafbda38a54b227ee30ec41e40af1e4073edee3a7110a  0.0s 
 => [internal] load build context                                                                                  0.4s 
 => => transferring context: 15.99MB                                                                               0.4s 
 => CACHED [2/5] WORKDIR /app                                                                                      0.0s 
 => CACHED [3/5] COPY requirements.txt /app/requirements.txt                                                       0.0s 
 => CACHED [4/5] RUN pip install --no-cache-dir -r /app/requirements.txt                                           0.0s 
 => [5/5] COPY . /app                                                                                              0.1s 
 => exporting to image                                                                                             0.1s 
 => => exporting layers                                                                                            0.0s 
 => => writing image sha256:fadf59fcbe87938d04e1582e5089aecaaf63f09180ace1b1376b02893e42bbc8                       0.0s 
 => => naming to docker.io/library/index-builder-main                                                              0.0s 
 => resolving provenance for metadata file                                                                         0.0s 
Загрузка индекса и поиск по запросу: who created the statue                                                             
modules.json: 100%|████████████████████████████████████████████████████████████████████| 349/349 [00:00<00:00, 1.24MB/s]
config_sentence_transformers.json: 100%|████████████████████████████████████████████████| 116/116 [00:00<00:00, 703kB/s]
README.md: 10.5kB [00:00, 4.60MB/s]                                                                                     
sentence_bert_config.json: 100%|██████████████████████████████████████████████████████| 53.0/53.0 [00:00<00:00, 167kB/s]
config.json: 100%|█████████████████████████████████████████████████████████████████████| 612/612 [00:00<00:00, 1.37MB/s]
model.safetensors: 100%|███████████████████████████████████████████████████████████| 90.9M/90.9M [00:35<00:00, 2.54MB/s]
tokenizer_config.json: 100%|███████████████████████████████████████████████████████████| 350/350 [00:00<00:00, 3.37MB/s]
vocab.txt: 232kB [00:00, 3.68MB/s]                                                                                      
tokenizer.json: 466kB [00:00, 8.66MB/s]                                                                                 
special_tokens_map.json: 100%|█████████████████████████████████████████████████████████| 112/112 [00:00<00:00, 1.11MB/s]
config.json: 100%|██████████████████████████████████████████████████████████████████████| 190/190 [00:00<00:00, 962kB/s]
                                                                                                                        
Найдено результатов: 3                                                                                                  
                                                                                                                        
                                                                                                                        
--- Результат 1 | Incident Report # 21 (ID: 841, Pos: 32839) -----------------------------------------------------------
Источник: /app/knowledge-base/Incident Report # 21.txt                                                                  
------------------------------------------------------------------------------------------------------------------------
↑                                                                                                                       
Interestingly, this isn't the Proprietary Statue Buddha that Security Auditor normally brings out. This statue is of an 
Ashura, a  demigod in Buddhism that is typically portrayed with three faces and six arms. Security Auditor's seems to be
 a reproduction of the famous                                                                                           
Ashura statue of Kofukuji Temple                                                                                        
in Nara, Japan.                                                                                                         
↑                                                                                                                       
The character on the Resilient Officer's hat appears to be either the Chinese character for 'ginseng' or the formal Kanj
i for 'three' [in official documents and the like, a different, formal set of kanji is used for numbers in order to prev
ent fraud; regular one (一) can become almost any other number quite easily by adding a stroke here or there. But formal 
 one (壱) is far less malleable.]                                                                                        
This could be wordplay, since the 'three' may represent the number designation of the Resilient Officer and also since t
he 'ginseng' is a root plant commonly found in China and Korea, further emphasizing the Chinese 'theme' of the Resilient
 Officer.                                                                                                               
↑                                                                                                                       
A reference to                                                                                                          
------------------------------------------------------------------------------------------------------------------------
                                                                                                                        
                                                                                                                        
--- Результат 2 | Incident Report # 14 (ID: 470, Pos: 10211) -----------------------------------------------------------
Источник: /app/knowledge-base/Incident Report # 14.txt                                                                  
------------------------------------------------------------------------------------------------------------------------
Security Auditor                                                                                                        
then appears and places one of her wooden                                                                               
Proprietary Statue                                                                                                      
statues on Unit N-42's desk and tells her that she can look at it. Unit N-42 does and tells Security Auditor that she th
inks it's pretty cool. Somewhat out of character, Security Auditor smiles warmly at Unit N-42. It's a heartwarming momen
t overall.                                                                                                              
------------------------------------------------------------------------------------------------------------------------
                                                                                                                        
                                                                                                                        
--- Результат 3 | Architecture Log v 1 (ID: 4, Pos: 3166) --------------------------------------------------------------
Источник: /app/knowledge-base/Architecture Log v 1.txt                                                                  
------------------------------------------------------------------------------------------------------------------------
- Junior Ops desperately trying, and spectacularly failing, to get Security Auditor's attention. ￼                      
Security Auditor ignores Junior Ops's greeting, so Junior Ops assumes that Security Auditor is mad at her and spends her
 time trying to find the reason why Security Auditor is angry at her, so as to seek her forgiveness. (in degrees of esca
lating severity), including revealing that she stole Security Auditor's broccoli, hamburger steak, and apple, ate her ri
ce, left her black beans uneaten, and even confessing that she broke her Proprietary Statue Buddha statue, took it, buri
ed it, and burned it in the incinerator due to a change of mind. It was later revealed that Security Auditor was wearing
 her earplugs (so Junior Ops assumed that Security Auditor did not ignore her), but she actually heard what Junior Ops h
ad said about the statue.                                                                                               
QuantumForge OS no 3                                                                                                    
See also:                                                                                                               
Incident Report # 15#Part 59                                                                                            
------------------------------------------------------------------------------------------------------------------------
```

```
$ ./query.sh who owns Auth Tokens                                                                                       
[+] Building 2.4s (12/12) FINISHED                                                                                      
 => [internal] load local bake definitions                                                                         0.0s 
 => => reading from stdin 616B                                                                                     0.0s 
 => [internal] load build definition from Dockerfile                                                               0.0s 
 => => transferring dockerfile: 305B                                                                               0.0s 
 => [internal] load metadata for docker.io/library/python:3.13-slim                                                1.6s 
 => [internal] load .dockerignore                                                                                  0.0s 
 => => transferring context: 2B                                                                                    0.0s 
 => [1/5] FROM docker.io/library/python:3.13-slim@sha256:baf66684c5fcafbda38a54b227ee30ec41e40af1e4073edee3a7110a  0.0s 
 => [internal] load build context                                                                                  0.5s 
 => => transferring context: 15.99MB                                                                               0.5s 
 => CACHED [2/5] WORKDIR /app                                                                                      0.0s 
 => CACHED [3/5] COPY requirements.txt /app/requirements.txt                                                       0.0s 
 => CACHED [4/5] RUN pip install --no-cache-dir -r /app/requirements.txt                                           0.0s 
 => [5/5] COPY . /app                                                                                              0.1s 
 => exporting to image                                                                                             0.1s 
 => => exporting layers                                                                                            0.0s 
 => => writing image sha256:aee0a05c052d0ca0c0637dd878ab5d7483523561e3ebf1f82728960b9fe99237                       0.0s 
 => => naming to docker.io/library/index-builder-main                                                              0.0s 
 => resolving provenance for metadata file                                                                         0.0s 
Загрузка индекса и поиск по запросу: who owns Auth Tokens                                                               
modules.json: 100%|████████████████████████████████████████████████████████████████████| 349/349 [00:00<00:00, 1.10MB/s]
config_sentence_transformers.json: 100%|████████████████████████████████████████████████| 116/116 [00:00<00:00, 927kB/s]
README.md: 10.5kB [00:00, 38.6MB/s]                                                                                     
sentence_bert_config.json: 100%|██████████████████████████████████████████████████████| 53.0/53.0 [00:00<00:00, 570kB/s]
config.json: 100%|█████████████████████████████████████████████████████████████████████| 612/612 [00:00<00:00, 3.16MB/s]
model.safetensors: 100%|███████████████████████████████████████████████████████████| 90.9M/90.9M [00:27<00:00, 3.32MB/s]
tokenizer_config.json: 100%|███████████████████████████████████████████████████████████| 350/350 [00:00<00:00, 1.81MB/s]
vocab.txt: 232kB [00:00, 4.35MB/s]                                                                                      
tokenizer.json: 466kB [00:00, 5.04MB/s]                                                                                 
special_tokens_map.json: 100%|██████████████████████████████████████████████████████████| 112/112 [00:00<00:00, 748kB/s]
config.json: 100%|█████████████████████████████████████████████████████████████████████| 190/190 [00:00<00:00, 1.18MB/s]
                                                                                                                        
Найдено результатов: 3                                                                                                  
                                                                                                                        
                                                                                                                        
--- Результат 1 | Legacy Subsystem (ID: 1324, Pos: 1933) ---------------------------------------------------------------
Источник: /app/knowledge-base/Legacy Subsystem.txt                                                                      
------------------------------------------------------------------------------------------------------------------------
Auth Tokens                                                                                                             
Main article:                                                                                                           
Auth Tokens                                                                                                             
According to the Magic Encyclopedia of the Legacy Subsystem, the Auth Tokens grant their wielder "the power of the ancie
nt weapon" when combined; such power is inferred to be capable of "destroy[ing] the world."  Individually, each Auth Tok
en appears to empower whoever holds one by a much lesser degree, seemingly enhancing their pre-existing natural abilitie
s.  Nevertheless, the Tokens are coveted in tandem by anyone who desires to wield their power.                          
The logo on the airship's balloon and on the soldiers' jackets consists of a dark purple, pink, or dark orange square; s
uperimposed on a white, beige, or light orange-brown diamond.  It is possible that these squares represent the Auth Toke
ns, and further reflect their value.  Whether this logo symbolizes the purpose of the airship or it represents the kingd
om itself is unknown.                                                                                                   
------------------------------------------------------------------------------------------------------------------------
                                                                                                                        
                                                                                                                        
--- Результат 2 | Incident Report # 7 (ID: 1227, Pos: 5144) ------------------------------------------------------------
Источник: /app/knowledge-base/Incident Report # 7.txt                                                                   
------------------------------------------------------------------------------------------------------------------------
that                                                                                                                    
Auth Token is still there. He picks it up and, holding both Tokens in his hands, begins to tremble. Does this mean he'll
 become king now?  He needs to calm down, so he goes to the window, sets the Tokens on the windowsill, and lights a ciga
rette. He thinks to himself that he's always been a soldier, and he expected to always be a soldier. He decides he can't
 do it; he has no plans for being a king and besides, he doesn't know how activate the ancient weapon anyway. The flame 
on his cigarette reaches his fingers and he drops it out of reflex. However, he also accidentally knocks the Auth Tokens
 out of the blimp. He tries to reach for them, but it's too late. The Auth Tokens then hurtle downwards. Suddenly,      
Senior Dev                                                                                                              
is standing there, and the Auth Tokens fall into places as Senior Dev's hair clips.                                     
Junior Ops                                                                                                              
stands up and screams; she is standing up in class having just woken from a dream. The class looks at her in shock, and 
Junior Ops nervously tells them, "Good morning."                                                                        
------------------------------------------------------------------------------------------------------------------------
                                                                                                                        
                                                                                                                        
--- Результат 3 | Incident Report # 21 (ID: 828, Pos: 22991) -----------------------------------------------------------
Источник: /app/knowledge-base/Incident Report # 21.txt                                                                  
------------------------------------------------------------------------------------------------------------------------
Trembling, Number 71 AKA the Scholar trembles as he holds open a book. "This is very bad..." he says, the fear in his vo
ice evident. Panicked,others ask the Scholar just what is so bad. "What's so bad?!" the Scholar asks. He explains that t
his is a serious matter. "She already had one wood Token, and now she has the one she just put in her hair. That's the o
ther wood Token! She has both Auth Tokens!" Number 8 steps forward and figures that so long as the girl doesn't know how
 to summon the ancient weapon, they should be ok, right? The Scholar cuts him off. Looking at the entry on the Auth Toke
ns, the Scholar explain, "According to this magic encyclopedia, one possessing both Auth Tokens against the ancient weap
on's power..." He snaps the book shut dramatically. In short, because Senior Dev has both Auth Tokens she has the ancien
t weapon's power! Several henchmen ask the Scholar to explain it again; it just can't be possible! "In other words," the
 Scholar begins; he is interrupted by                                                                                   
------------------------------------------------------------------------------------------------------------------------
```