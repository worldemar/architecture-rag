import faiss
import numpy as np

# наши «документы» — 5-мерные эмбеддинги
embeddings = np.random.randn(10, 5).astype('float32')

# создаём индекс «cosine = L2 после нормализации»
faiss.normalize_L2(embeddings)
index = faiss.IndexFlatIP(5)          # IP = inner product ≈ cosine
index.add(embeddings)                # кладём 10 векторов в индекс

# ищем 3 ближайших к новому запросу
query = np.random.randn(1, 5).astype('float32')
faiss.normalize_L2(query)
distances, ids = index.search(query, k=3)

print(ids)          # индексы соседей
print(distances)    # косинусные близости