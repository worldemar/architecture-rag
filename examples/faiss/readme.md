# Пример: FAISS

## Содержимое директории

- [Dockerfile](Dockerfile) - docker-файл для сборки образа с Python и зависимостями
- [compose.yml](compose.yml) - compose-файл для сборки и запуска сервиса `main`
- [requirements.txt](requirements.txt) - зависимости Python
- [main.py](main.py) - простой пример FAISS
- [run.sh](run.sh) - скрипт запуска для удобства

## Пример вывода

```
$ ./run.sh                                                                     
[+] Building 14.9s (14/14) FINISHED                                            
 => [internal] load local bake definitions                                 0.0s
 => => reading from stdin 590B                                             0.0s
 => [internal] load build definition from Dockerfile                       0.0s
 => => transferring dockerfile: 523B                                       0.0s
 => [internal] load metadata for docker.io/library/python:3.7-slim         0.8s
 => [internal] load .dockerignore                                          0.0s
 => => transferring context: 2B                                            0.0s
 => [1/7] FROM docker.io/library/python:3.7-slim@sha256:b53f496ca43e5af69  0.0s
 => [internal] load build context                                          0.0s
 => => transferring context: 669B                                          0.0s
 => CACHED [2/7] WORKDIR /app                                              0.0s
 => CACHED [3/7] RUN set -eux     && apt-get update     && apt-get instal  0.0s
 => CACHED [4/7] COPY requirements.txt /app/requirements.txt               0.0s
 => [5/7] RUN pip install --no-cache-dir -r /app/requirements.txt         13.3s
 => [6/7] RUN ldconfig                                                     0.3s
 => [7/7] COPY . /app                                                      0.0s
 => exporting to image                                                     0.2s
 => => exporting layers                                                    0.2s
 => => writing image sha256:f06fdb59bc4d7787fb3828b41f0643a6ec379eb4951d3  0.0s
 => => naming to docker.io/library/faiss-main                              0.0s
 => resolving provenance for metadata file                                 0.0s
[[8 6 9]]                                                                      
[[0.6596647  0.5880156  0.49941343]]                                           
```
