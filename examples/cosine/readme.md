# Пример: Cosine similarity (cosine)

## Содержимое директории

- [Dockerfile](Dockerfile) - docker-файл для сборки образа с Python и зависимостями
- [compose.yml](compose.yml) - compose-файл для сборки и запуска сервиса `main`
- [requirements.txt](requirements.txt) - зависимости Python (sentence-transformers)
- [main.py](main.py) - считает эмбеддинги предложений и выводит косинусное сходство
- [run.sh](run.sh) - скрипт запуска для удобства

## Пример вывода

```
$ ./run.sh                                                                      
[+] Building 2.3s (12/12) FINISHED                                              
 => [internal] load local bake definitions                                 0.0s 
 => => reading from stdin 594B                                             0.0s 
 => [internal] load build definition from Dockerfile                       0.0s 
 => => transferring dockerfile: 298B                                       0.0s 
 => [internal] load metadata for docker.io/library/python:3.13-slim        2.0s 
 => [internal] load .dockerignore                                          0.0s 
 => => transferring context: 2B                                            0.0s 
 => [1/5] FROM docker.io/library/python:3.13-slim@sha256:baf66684c5fcafbd  0.0s 
 => [internal] load build context                                          0.0s 
 => => transferring context: 917B                                          0.0s 
 => CACHED [2/5] WORKDIR /app                                              0.0s 
 => CACHED [3/5] COPY requirements.txt /app/requirements.txt               0.0s 
 => CACHED [4/5] RUN pip install --no-cache-dir -r /app/requirements.txt   0.0s 
 => [5/5] COPY . /app                                                      0.0s 
 => exporting to image                                                     0.0s 
 => => exporting layers                                                    0.0s 
 => => writing image sha256:70a48e01b26ebfffb7886fc20436806ac1df99d9c2665  0.0s 
 => => naming to docker.io/library/cosine-main                             0.0s 
 => resolving provenance for metadata file                                 0.0s 
modules.json: 100%|████████████████████████████| 349/349 [00:00<00:00, 3.55MB/s]
config_sentence_transformers.json: 100%|████████| 116/116 [00:00<00:00, 492kB/s]
README.md: 10.5kB [00:00, 28.4MB/s]                                             
sentence_bert_config.json: 100%|██████████████| 53.0/53.0 [00:00<00:00, 619kB/s]
config.json: 100%|█████████████████████████████| 612/612 [00:00<00:00, 5.29MB/s]
model.safetensors: 100%|███████████████████| 90.9M/90.9M [00:34<00:00, 2.63MB/s]
tokenizer_config.json: 100%|███████████████████| 350/350 [00:00<00:00, 2.78MB/s]
vocab.txt: 232kB [00:00, 3.14MB/s]                                              
tokenizer.json: 466kB [00:00, 8.72MB/s]                                         
special_tokens_map.json: 100%|██████████████████| 112/112 [00:00<00:00, 584kB/s]
config.json: 100%|█████████████████████████████| 190/190 [00:00<00:00, 1.19MB/s]
Cosine similarity between 0 and 1: 0.7714                                       
Самое похожее на первое: «Кот сидит на полу.»                                   
```