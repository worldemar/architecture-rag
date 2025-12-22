import os
import time
import re
import numpy as np
import faiss
import chromadb
from chromadb.config import Settings
from sentence_transformers import SentenceTransformer
from scipy import stats

def load_and_preprocess_text(file_path):
    if not os.path.exists(file_path):
        raise RuntimeError(f"Файл {file_path} не найден.")
    print(f'Загружаем данные из {file_path}')
    
    with open(file_path, 'r', encoding='utf-8') as f:
        text = f.read()
    
    # Очистка текста: замена переносов строк и лишних пробелов на один пробел
    text = re.sub(r'\s+', ' ', text)
    
    # Разбиение на предложения (упрощенно)
    # Ищем знаки завершения предложения, за которыми следует пробел и заглавная буква или конец строки
    sentences = re.split(r'(?<=[.!?])\s+', text)


    # Фильтрация: убираем слишком короткие "предложения" и лишние пробелы
    cleaned_sentences = [s.strip() for s in sentences if len(s.strip()) > 5]

    # Для отладки покажем статистику загруженных предложений
    print(f'В файле найдено {len(sentences)} предложений')
    print(f'Загружено {len(cleaned_sentences)} предложений для теста (длина более 5)')
    cleaned_sentences.sort(key=lambda x: len(x))
    print(f'Самое короткое предложение - длина {len(cleaned_sentences[0])}:\n"{cleaned_sentences[0]}"')
    print(f'Самое длинное предложение - длина {len(cleaned_sentences[-1])}:\n"{cleaned_sentences[-1]}"')
    average_sentence_length = sum(len(s) for s in cleaned_sentences) / len(cleaned_sentences)
    print(f'Средняя длина предложений: {average_sentence_length:.2f}')

    return cleaned_sentences

def calculate_stats(times):
    mean = np.mean(times)
    std = np.std(times)
    n = len(times)
    se = std / np.sqrt(n)
    h = se * stats.t.ppf((1 + 0.95) / 2., n-1)
    return mean, std, h

def benchmark_faiss(embeddings, query_emb, n_runs=10):
    dim = embeddings.shape[1]
    embeddings_f32 = embeddings.astype('float32')
    query_emb_f32 = query_emb.astype('float32')
    
    # Замер индексации
    idx_times = []
    for _ in range(n_runs):
        start_idx = time.time()
        index = faiss.IndexFlatL2(dim)
        index.add(embeddings_f32)
        idx_times.append(time.time() - start_idx)
    idx_mean, _, idx_ci = calculate_stats(idx_times)
    
    # Замер поиска
    index = faiss.IndexFlatL2(dim)
    index.add(embeddings_f32)
    search_times = []
    for _ in range(n_runs):
        start_search = time.time()
        D, I = index.search(query_emb_f32, 10)
        search_times.append(time.time() - start_search)
    
    search_mean, _, search_ci = calculate_stats(search_times)
    return (idx_mean, idx_ci), (search_mean, search_ci)

def benchmark_chroma(embeddings, query_emb, sentences, n_runs=10):
    # Настройка клиента
    client = chromadb.Client(Settings(allow_reset=True))
    
    # Замер индексации
    idx_times = []
    ids = [str(i) for i in range(len(sentences))]
    embeddings_list = embeddings.tolist()
    query_emb_list = query_emb.tolist()
    
    for _ in range(n_runs):
        client.reset()
        collection = client.create_collection(name="benchmark_coll")
        
        start_idx = time.time()
        collection.add(
            embeddings=embeddings_list,
            documents=sentences,
            ids=ids
        )
        idx_times.append(time.time() - start_idx)
    idx_mean, _, idx_ci = calculate_stats(idx_times)
    
    # Замер поиска
    search_times = []
    # Используем последнюю созданную коллекцию
    for _ in range(n_runs):
        start_search = time.time()
        results = collection.query(
            query_embeddings=query_emb_list,
            n_results=10
        )
        search_times.append(time.time() - start_search)
    search_mean, _, search_ci = calculate_stats(search_times)

    return (idx_mean, idx_ci), (search_mean, search_ci)

if __name__ == "__main__":
    print("--- ЗАПУСК БЕНЧМАРКА ВЕКТОРНЫХ БАЗ ДАННЫХ ---")

    sentences = load_and_preprocess_text("alice-in-wonderland.txt")

    # Используем одну модель для чистоты эксперимента
    model_name = "paraphrase-multilingual-MiniLM-L12-v2"
    model = SentenceTransformer(model_name)
    
    print(f"Генерация эмбеддингов для {len(sentences)} строк ...")
    embeddings = model.encode(sentences, convert_to_numpy=True, show_progress_bar=True)
    
    query = "Белый кролик с часами"
    query_emb = model.encode([query], convert_to_numpy=True)
    
    RUNS = 1000
    print(f"\nPerformance-тест по индексации и поиску. Запрос \"{query}\"\n")
    
    (faiss_idx_mean, faiss_idx_ci), (faiss_search_mean, faiss_search_ci) = benchmark_faiss(embeddings, query_emb, n_runs=RUNS)
    
    # Проверка качества FAISS
    dim = embeddings.shape[1]
    index = faiss.IndexFlatL2(dim)
    index.add(embeddings.astype('float32'))
    D, I = index.search(query_emb.astype('float32'), 10)
    
    print(f"\nFAISS Top-10 (L2 Distances):")
    print(f"{'ID':<6} | {'Distance':<10} | {'Sentence'}")
    print("-" * 50)
    for dist, idx in zip(D[0], I[0]):
        print(f"{idx:<6} | {dist:<10.4f} | {sentences[idx]}")

    (chroma_idx_mean, chroma_idx_ci), (chroma_search_mean, chroma_search_ci) = benchmark_chroma(embeddings, query_emb, sentences, n_runs=RUNS)
    
    # Проверка качества ChromaDB
    client = chromadb.Client(Settings(allow_reset=True))
    collection = client.get_collection(name="benchmark_coll")
    results = collection.query(query_embeddings=query_emb.tolist(), n_results=10)
    
    print(f"\nChromaDB Top-10 (L2 Distances):")
    print(f"{'ID':<6} | {'Distance':<10} | {'Sentence'}")
    print("-" * 50)
    for dist, idx in zip(results['distances'][0], results['ids'][0]):
        print(f"{idx:<6} | {dist:<10.4f} | {sentences[int(idx)]}")
    
    print(f"\n--- ИТОГИ БЕНЧМАРКА FAISS vs ChromaDB - {RUNS} запусков, погрешность для 95% CI ---\n")
    print(f"{'Параметр':<30} | {'FAISS':<20} | {'ChromaDB':<20}")
    print("-" * 75)
    
    idx_faiss = f"{faiss_idx_mean:.6f} (±{faiss_idx_ci:.6f})"
    idx_chroma = f"{chroma_idx_mean:.6f} (±{chroma_idx_ci:.6f})"
    print(f"{'Время индексации (сек)':<30} | {idx_faiss:<20} | {idx_chroma:<20}")
    
    search_faiss = f"{faiss_search_mean:.6f} (±{faiss_search_ci:.6f})"
    search_chroma = f"{chroma_search_mean:.6f} (±{chroma_search_ci:.6f})"
    print(f"{'Время поиска (сек)':<30} | {search_faiss:<20} | {search_chroma:<20}")
