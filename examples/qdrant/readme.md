# Пример: Qgrant

## Содержимое директории

- [Dockerfile](Dockerfile) - docker-файл для сборки образа с Python и зависимостями
- [compose.yml](compose.yml) - compose-файл для сборки и запуска сервиса `main`
- [requirements.txt](requirements.txt) - зависимости Python
- [main.py](main.py) - простой пример Qdrant
- [run.sh](run.sh) - скрипт запуска для удобства

## Пример вывода

```
$ ./run.sh                                                                      
[+] Running 2/2                                                                 
 ✔ Network qdrant_default  Created                                         0.0s 
 ✔ Container qdrant        Started                                         0.3s 
[+] Creating 1/1                                                                
 ✔ Container qdrant  Running                                               0.0s 
[+] Building 1.4s (12/12) FINISHED                                              
 => [internal] load local bake definitions                                 0.0s 
 => => reading from stdin 594B                                             0.0s 
 => [internal] load build definition from Dockerfile                       0.0s 
 => => transferring dockerfile: 298B                                       0.0s 
 => [internal] load metadata for docker.io/library/python:3.14-slim        0.9s 
 => [internal] load .dockerignore                                          0.0s 
 => => transferring context: 2B                                            0.0s 
 => [1/5] FROM docker.io/library/python:3.14-slim@sha256:2751cbe93751f014  0.0s 
 => [internal] load build context                                          0.1s 
 => => transferring context: 5.26kB                                        0.0s 
 => CACHED [2/5] WORKDIR /app                                              0.0s 
 => CACHED [3/5] COPY requirements.txt /app/requirements.txt               0.0s 
 => CACHED [4/5] RUN pip install --no-cache-dir -r /app/requirements.txt   0.0s 
 => [5/5] COPY . /app                                                      0.0s 
 => exporting to image                                                     0.1s 
 => => exporting layers                                                    0.0s 
 => => writing image sha256:d554c1fddf3dce2dc644fcf985a2ab77d6427c2d06212  0.0s 
 => => naming to docker.io/library/qdrant-main                             0.0s 
 => resolving provenance for metadata file                                 0.0s 
/app/main.py:7: DeprecationWarning: `recreate_collection` method is deprecated a
nd will be removed in the future. Use `collection_exists` to check collection ex
istence and `create_collection` instead.                                        
  client.recreate_collection(                                                   
['9726c07c-9100-483b-b0f0-40b72ec0643f', '534295c4-4a8f-436e-a6e4-da68cd77cb7c',
 'aab18302-7dd9-4b93-87a3-4068d2197e3e']                                        
[+] Running 2/2                                                                 
 ✔ Container qdrant        Removed                                         0.3s 
 ✔ Network qdrant_default  Removed                                         0.3s 
```
