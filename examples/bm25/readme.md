# Пример: BM25 (bm25)

## Содержимое директории

- [Dockerfile](Dockerfile) - docker-файл для сборки образа с Python и зависимостями
- [compose.yml](compose.yml) - compose-файл для сборки и запуска сервиса `main`
- [requirements.txt](requirements.txt) - зависимости Python (rank-bm25)
- [main.py](main.py) - пример ранжирования документов по BM25, печатает скор для каждого документа
- [run.sh](run.sh) - скрипт запуска для удобства

## Пример вывода

```
$ ./run.sh                                                                      
[+] Building 2.2s (12/12) FINISHED                                              
 => [internal] load local bake definitions                                 0.0s 
 => => reading from stdin 586B                                             0.0s 
 => [internal] load build definition from Dockerfile                       0.0s 
 => => transferring dockerfile: 298B                                       0.0s 
 => [internal] load metadata for docker.io/library/python:3.13-slim        1.9s 
 => [internal] load .dockerignore                                          0.0s 
 => => transferring context: 2B                                            0.0s 
 => [1/5] FROM docker.io/library/python:3.13-slim@sha256:baf66684c5fcafbd  0.0s 
 => [internal] load build context                                          0.0s 
 => => transferring context: 178B                                          0.0s 
 => CACHED [2/5] WORKDIR /app                                              0.0s 
 => CACHED [3/5] COPY requirements.txt /app/requirements.txt               0.0s 
 => CACHED [4/5] RUN pip install --no-cache-dir -r /app/requirements.txt   0.0s 
 => CACHED [5/5] COPY . /app                                               0.0s 
 => exporting to image                                                     0.0s 
 => => exporting layers                                                    0.0s 
 => => writing image sha256:e2f36c8dbbe5d567b10b876875fdea08fa0749ee35baa  0.0s 
 => => naming to docker.io/library/bm25-main                               0.0s 
 => resolving provenance for metadata file                                 0.0s 
0.56    Москва - столица России.                                                
0.00    Санкт-Петербург известен своими белыми ночами.                          
0.00    Новосибирск - крупный научный центр Сибири.                             
```