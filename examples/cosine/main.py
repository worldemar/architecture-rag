# !pip install sentence-transformers scikit-learn  # раскомментируйте при первом запуске

from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

# 1. Загружаем модель. Для небольших задач подойдёт компактная all-MiniLM.
model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

# 2. Исходные предложения

sentences = [
    "Кошка сидит на ковре.",
    "На ковролине лежит пёс.",
    "Солнечный день на пляже.",
    "Девочка читает книгу в парке.",
    "Мальчик играет в футбол во дворе.",
    "Пёс бежит по зелёной лужайке.",
    "Яблочный пирог пахнет из кухни.",
    "Фильм начинается поздно вечером.",
    "Поезд прибывает на станцию через пять минут.",
    "Зимой река покрывается льдом.",
    "Кот сидит на полу."
]

# 3. Считаем эмбеддинги (по одному вектору на каждый текст)
embeddings = model.encode(sentences, convert_to_numpy=True)

# 4. Косинусное сходство: матрица 3×3
cosine_sim_matrix = cosine_similarity(embeddings)

# 5. Для примера выведем сходство первых двух предложений
print(f"Cosine similarity between 0 and 1: {cosine_sim_matrix[0, 1]:.4f}")

# Если нужно узнать наиболее близкое предложение к первому:
closest_idx = np.argsort(-cosine_sim_matrix[0])[0]  # [1] — само предложение, поэтому берём следующий
print(f"Самое похожее на первое: «{sentences[closest_idx]}»")