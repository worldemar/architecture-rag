# Пример: Keras cat detector (keras-cat-detector)

## Содержимое директории

- [Dockerfile](Dockerfile) - docker-файл для сборки образа с Python и зависимостями
- [compose.yml](compose.yml) - compose-файл для сборки и запуска сервиса `main`
- [requirements.txt](requirements.txt) - зависимости Python (tensorflow-cpu)
- [main.py](main.py) - создает простую CNN-модель в Keras, компилирует и печатает саммари
- [run.sh](run.sh) - скрипт запуска для удобства

## Пример вывода

```
$ ./run.sh                                                                      
[+] Building 1.7s (12/12) FINISHED                                              
 => [internal] load local bake definitions                                 0.0s 
 => => reading from stdin 642B                                             0.0s 
 => [internal] load build definition from Dockerfile                       0.0s 
 => => transferring dockerfile: 298B                                       0.0s 
 => [internal] load metadata for docker.io/library/python:3.13-slim        1.4s 
 => [internal] load .dockerignore                                          0.0s 
 => => transferring context: 2B                                            0.0s 
 => [1/5] FROM docker.io/library/python:3.13-slim@sha256:baf66684c5fcafbd  0.0s 
 => [internal] load build context                                          0.0s 
 => => transferring context: 856B                                          0.0s 
 => CACHED [2/5] WORKDIR /app                                              0.0s 
 => CACHED [3/5] COPY requirements.txt /app/requirements.txt               0.0s 
 => CACHED [4/5] RUN pip install --no-cache-dir -r /app/requirements.txt   0.0s 
 => [5/5] COPY . /app                                                      0.0s 
 => exporting to image                                                     0.0s 
 => => exporting layers                                                    0.0s 
 => => writing image sha256:6c129c23d809a0f6465af625382cb83b0b95436c5b88c  0.0s 
 => => naming to docker.io/library/keras-cat-detector-main                 0.0s 
 => resolving provenance for metadata file                                 0.0s 
/usr/local/lib/python3.13/site-packages/keras/src/layers/convolutional/base_conv
.py:113: UserWarning: Do not pass an `input_shape`/`input_dim` argument to a lay
er. When using Sequential models, prefer using an `Input(shape)` object as the f
irst layer in the model instead.                                                
  super().__init__(activity_regularizer=activity_regularizer, **kwargs)         
Model: "sequential"                                                             
┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━┓    
┃ Layer (type)                    ┃ Output Shape           ┃       Param # ┃    
┡━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━┩    
│ conv2d (Conv2D)                 │ (None, 222, 222, 32)   │           896 │    
├─────────────────────────────────┼────────────────────────┼───────────────┤    
│ max_pooling2d (MaxPooling2D)    │ (None, 111, 111, 32)   │             0 │    
├─────────────────────────────────┼────────────────────────┼───────────────┤    
│ flatten (Flatten)               │ (None, 394272)         │             0 │    
├─────────────────────────────────┼────────────────────────┼───────────────┤    
│ dense (Dense)                   │ (None, 128)            │    50,466,944 │    
├─────────────────────────────────┼────────────────────────┼───────────────┤    
│ dense_1 (Dense)                 │ (None, 1)              │           129 │    
└─────────────────────────────────┴────────────────────────┴───────────────┘    
 Total params: 50,467,969 (192.52 MB)                                           
 Trainable params: 50,467,969 (192.52 MB)                                       
 Non-trainable params: 0 (0.00 B)                                               
```