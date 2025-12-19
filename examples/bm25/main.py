# pip install rank_bm25
from rank_bm25 import BM25Okapi

# 1) Небольшой корпус документов
corpus = [
    "Москва — столица России.",
    "Санкт-Петербург известен своими белыми ночами.",
    "Новосибирск — крупный научный центр Сибири."
]

# 2) Простейшая токенизация (split по пробелу + lower)
tokenized_corpus = [doc.lower().split() for doc in corpus]

# 3) «Обучаем» BM25 (на деле просто сохраняются частоты слов)
bm25 = BM25Okapi(tokenized_corpus)

# 4) Запрос
query = "столица России"
tokenized_query = query.lower().split()

# 5) Считаем оценки релевантности для каждого документа
scores = bm25.get_scores(tokenized_query)

# 6) Выводим документы, отсортированные по убыванию BM25-скора
for doc, score in sorted(zip(corpus, scores), key=lambda x: x[1], reverse=True):
    print(f"{score:.2f}\t{doc}")