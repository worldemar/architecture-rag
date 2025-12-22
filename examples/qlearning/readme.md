# Пример: Q-Learning

## Содержимое директории

- [Dockerfile](Dockerfile) - docker-файл для сборки образа с Python и зависимостями
- [compose.yml](compose.yml) - compose-файл для сборки и запуска сервиса `main`
- [requirements.txt](requirements.txt) - зависимости Python (pandas)
- [main.py](main.py) - простой пример Q-Learning в среде 4x4, печатает итоговую Q-таблицу
- [run.sh](run.sh) - скрипт запуска для удобства

## Пример вывода

```
$ ./run.sh                                                                     
[+] Building 1.5s (12/12) FINISHED                                             
 => [internal] load local bake definitions                                 0.0s
 => => reading from stdin 606B                                             0.0s
 => [internal] load build definition from Dockerfile                       0.0s
 => => transferring dockerfile: 298B                                       0.0s
 => [internal] load metadata for docker.io/library/python:3.13-slim        0.9s
 => [internal] load .dockerignore                                          0.0s
 => => transferring context: 2B                                            0.0s
 => [1/5] FROM docker.io/library/python:3.13-slim@sha256:baf66684c5fcafbd  0.0s
 => [internal] load build context                                          0.0s
 => => transferring context: 1.44kB                                        0.0s
 => CACHED [2/5] WORKDIR /app                                              0.0s
 => CACHED [3/5] COPY requirements.txt /app/requirements.txt               0.0s
 => CACHED [4/5] RUN pip install --no-cache-dir -r /app/requirements.txt   0.0s
 => [5/5] COPY . /app                                                      0.0s
 => exporting to image                                                     0.2s
 => => exporting layers                                                    0.0s
 => => writing image sha256:78d2a0fad822938aedc7e944a79dca51cdd433177f50d  0.1s
 => => naming to docker.io/library/qlearning-main                          0.0s
 => resolving provenance for metadata file                                 0.0s
       Вверх      Вниз     Влево    Вправо                                     
0   0.000000  0.398021  0.000000  0.590490                                     
1   0.000000  0.424331  0.475391  0.656100                                     
2   0.000000  0.539335  0.504256  0.729000                                     
3   0.000000  0.810000  0.653020  0.000000                                     
4   0.531441  0.163056  0.000000  0.266235                                     
5   0.590490  0.056901  0.090876  0.236352                                     
6   0.656093  0.150462  0.162953  0.278559                                     
7   0.639649  0.900000  0.561912  0.000000                                     
8   0.478296  0.086651  0.000000  0.142899                                     
9   0.530995  0.000322  0.114712  0.219452                                     
10  0.192287  0.341298  0.181104  0.900000                                     
11  0.795247  1.000000  0.783256  0.000000                                     
12  0.430252  0.000000  0.000000  0.136304                                     
13  0.189240  0.000000  0.371716  0.000000                                     
14  0.802403  0.000000  0.079894  0.100000                                     
15  0.000000  0.000000  0.000000  0.000000                                     
```
