# Пример: TF-IDF в scikit-learn (sklearn-meaning)

## Содержимое директории

- [Dockerfile](Dockerfile) - docker-файл для сборки образа с Python и зависимостями
- [compose.yml](compose.yml) - compose-файл для сборки и запуска сервиса `main`
- [requirements.txt](requirements.txt) - зависимости Python (scikit-learn)
- [main.py](main.py) - пример использования `TfidfVectorizer` и печать результата в консоль
- [run.sh](run.sh) - скрипт запуска для удобства

## Пример вывода

```
$ ./run.sh                                                                     
[+] Building 2.0s (12/12) FINISHED                                             
 => [internal] load local bake definitions                                 0.0s
 => => reading from stdin 630B                                             0.0s
 => [internal] load build definition from Dockerfile                       0.0s
 => => transferring dockerfile: 298B                                       0.0s
 => [internal] load metadata for docker.io/library/python:3.13-slim        1.7s
 => [internal] load .dockerignore                                          0.0s
 => => transferring context: 2B                                            0.0s
 => [1/5] FROM docker.io/library/python:3.13-slim@sha256:baf66684c5fcafbd  0.0s
 => [internal] load build context                                          0.0s
 => => transferring context: 4.31kB                                        0.0s
 => CACHED [2/5] WORKDIR /app                                              0.0s
 => CACHED [3/5] COPY requirements.txt /app/requirements.txt               0.0s
 => CACHED [4/5] RUN pip install --no-cache-dir -r /app/requirements.txt   0.0s
 => [5/5] COPY . /app                                                      0.0s
 => exporting to image                                                     0.0s
 => => exporting layers                                                    0.0s
 => => writing image sha256:907d8c1889fdc02254cfb2805330384e6f0d850434870  0.0s
 => => naming to docker.io/library/sklearn-meaning-main                    0.0s
 => resolving provenance for metadata file                                 0.0s
<class 'scipy.sparse._csr.csr_matrix'> (2, 4)                                  
['кофе' 'молоком' 'сахаром' 'чай']                                             
<Compressed Sparse Row sparse matrix of dtype 'float64'                        
        with 5 stored elements and shape (2, 4)>                               
  Coords        Values                                                         
  (0, 0)        0.8523191976057887                                             
  (0, 1)        0.3032160644503863                                             
  (0, 2)        0.42615959880289433                                            
  (1, 1)        0.5797386715376657                                             
  (1, 3)        0.8148024746671689                                             
                                                                               
```