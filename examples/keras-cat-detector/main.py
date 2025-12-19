from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Conv2D, MaxPooling2D, Flatten, Dense

# Инициализация модели последовательного типа
model = Sequential([
    
    # Первый свёрточный слой (Conv2D), применяет 32 фильтра 3x3, ReLU для активации
    Conv2D(32, (3, 3), activation='relu', input_shape=(224, 224, 3)),
    
    # Пулинговый слой (MaxPooling2D) для уменьшения размерности изображения, выборка максимальных значений в области 2x2
    MaxPooling2D(pool_size=(2, 2)),
    
    # Преобразование 2D данных в одномерный вектор для передачи в полносвязный слой
    Flatten(),
    
    # Полносвязный слой с 128 нейронами и функцией активации ReLU
    Dense(128, activation='relu'),
    
    # Выходной слой с одним нейроном для классификации (кошка/не кошка), сигмоидальная активация для бинарной классификации
    Dense(1, activation='sigmoid')
])

# Компиляция модели: используем Adam как оптимизатор и бинарную кросс-энтропию для функции потерь, метрика - точность
model.compile(optimizer='adam', loss='binary_crossentropy', metrics=['accuracy'])

# Вывод структуры модели
model.summary()
