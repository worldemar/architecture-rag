from qdrant_client import QdrantClient, models
import numpy as np, uuid

client = QdrantClient(url="http://qdrant:6333")

# 3. Создаём коллекцию на 384-мерных векторах
client.recreate_collection(
    collection_name="docs",
    vectors_config={"size": 384, "distance": "Cosine"}
)

# 4. Загружаем данные с метаданными
points = [
    {
        "id": str(uuid.uuid4()),
        "vector": np.random.rand(384).tolist(),
        "payload": {"author": "Alice", "topic": "RAG"}
    }
    for _ in range(10)
]
client.upsert(collection_name="docs", points=points)

# 5. Ищем ближайшие, фильтруя по автору

# это чаасть примера из урока, не рабочая
# hits = client.search(
#     collection_name="docs",
#     query_vector=np.random.rand(384).tolist(),
#     limit=3,
#     query_filter={"must": [{"key": "author", "match": {"value": "Alice"}}]}
# )
# print([h.id for h in hits])

# работающая альтернатива
hits = client.query_points(
    collection_name="docs",
    query=np.random.rand(384).tolist(),
    limit=3,
    query_filter=models.Filter(
        must=[
            models.FieldCondition(
                key="author",
                match=models.MatchValue(
                    value="Alice",
                )
            )
        ]
    )
)
print([h.id for h in hits.points])
