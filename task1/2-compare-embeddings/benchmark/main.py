import os
import time
import numpy as np
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
from scipy import stats

# Исходные данные для теста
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
    "Кот сидит на полу.",
    "Разработка программного обеспечения - сложный процесс.",
    "Искусственный интеллект меняет мир.",
    "Вчера был сильный дождь.",
    "Сегодня светит яркое солнце."
]

def calculate_stats(times):
    mean = np.mean(times)
    std = np.std(times)
    n = len(times)
    se = std / np.sqrt(n)
    h = se * stats.t.ppf((1 + 0.95) / 2., n-1)
    return mean, std, h

def run_benchmark(model_name, n_runs=10):
    print(f"\n--- Тестирование модели: {model_name} ---")
    
    # 1. Замеряем время первой загрузки (warmup)
    start_load = time.time()
    model = SentenceTransformer(model_name)
    load_time = time.time() - start_load
    print(f"Время загрузки модели: {load_time:.2f} сек")
    
    # 2. Основной бенчмарк
    times = []
    embeddings = None
    for _ in range(n_runs):
        start = time.time()
        # Для E5 моделей рекомендуется добавлять префикс query/passage
        prefix = "query: " if "e5" in model_name.lower() else ""
        test_data = [prefix + s for s in sentences]
        embeddings = model.encode(test_data, convert_to_numpy=True)
        times.append(time.time() - start)
    
    mean, std, ci = calculate_stats(times)
    print(f"Среднее время инференса: {mean:.4f} сек (±{ci:.4f} для 95% CI)")
    print(f"Размерность вектора: {embeddings.shape[1]}")
    
    return model, embeddings, {"load_time": load_time, "inf_mean": mean, "inf_ci": ci}

def compare_quality(model_a, emb_a, model_b, emb_b, names, n_runs=10):
    query = "Маленький котенок отдыхает"
    print(f"\nСравнение качества и скорости поиска по запросу: '{query}' ({n_runs} запусков)")
    
    results = []

    for i, (model, emb) in enumerate([(model_a, emb_a), (model_b, emb_b)]):
        prefix = "query: " if "e5" in str(model.model_card_data.base_model).lower() or "e5" in str(model).lower() else ""
        
        search_times = []
        top_k = None
        for _ in range(n_runs):
            start_search = time.time()
            q_emb = model.encode([prefix + query])[0]
            sims = cosine_similarity([q_emb], emb)[0]
            search_times.append(time.time() - start_search)
            
            if top_k is None:
                idxs = np.argsort(-sims)[:3]
                top_k = [(sentences[j], sims[j]) for j in idxs]
        
        mean, std, ci = calculate_stats(search_times)
        
        results.append({
            "name": names[i],
            "search_time_mean": mean,
            "search_time_ci": ci,
            "top_k": top_k
        })

        print(f"\nТоп-3 ({names[i]}):")
        print(f"Среднее время поиска: {mean:.6f} сек (±{ci:.6f} для 95% CI)")
        for res, score in top_k:
            print(f"{score:.4f} | {res}")
            
    return results

if __name__ == "__main__":
    RUNS = 10
    
    # Модель A: Легкая
    name_a = "paraphrase-multilingual-MiniLM-L12-v2"
    model_a, emb_a, stats_a = run_benchmark(name_a, n_runs=RUNS)
    
    # Модель B: Тяжелая (E5 Large)
    name_b = "intfloat/multilingual-e5-large"
    model_b, emb_b, stats_b = run_benchmark(name_b, n_runs=RUNS)
    
    search_results = compare_quality(model_a, emb_a, model_b, emb_b, [name_a, name_b], n_runs=RUNS)
    
    print("--- ИТОГИ БЕНЧМАРКА ---")
    
    col_width = max(len(name_a), len(name_b))
    print(f"{'Параметр':<30} | {name_a:<{col_width}} | {name_b:<{col_width}}")
    print("-" * (33 + col_width * 2 + 3))
    
    print(f"{'Время загрузки (сек)':<30} | {stats_a['load_time']:<{col_width}.2f} | {stats_b['load_time']:<{col_width}.2f}")
    
    inf_a = f"{stats_a['inf_mean']:.4f} (±{stats_a['inf_ci']:.4f})"
    inf_b = f"{stats_b['inf_mean']:.4f} (±{stats_b['inf_ci']:.4f})"
    print(f"{'Инференс (сек)':<30} | {inf_a:<{col_width}} | {inf_b:<{col_width}}")
    
    print(f"{'Размерность вектора':<30} | {str(emb_a.shape[1]):<{col_width}} | {str(emb_b.shape[1]):<{col_width}}")
    
    time_a = f"{search_results[0]['search_time_mean']:.6f} (±{search_results[0]['search_time_ci']:.6f})"
    time_b = f"{search_results[1]['search_time_mean']:.6f} (±{search_results[1]['search_time_ci']:.6f})"
    print(f"{'Поиск (сек)':<30} | {time_a:<{col_width}} | {time_b:<{col_width}}")
    
    top_res_a = f"{search_results[0]['top_k'][0][1]:.4f}: {search_results[0]['top_k'][0][0]}"
    top_res_b = f"{search_results[1]['top_k'][0][1]:.4f}: {search_results[1]['top_k'][0][0]}"
    
    # Обрезаем текст, если он слишком длинный
    top_res_a = (top_res_a[:col_width-3] + '..') if len(top_res_a) > col_width else top_res_a
    top_res_b = (top_res_b[:col_width-3] + '..') if len(top_res_b) > col_width else top_res_b
    
    print(f"{'Лучший результат':<30} | {top_res_a:<{col_width}} | {top_res_b:<{col_width}}")

    speedup = search_results[1]['search_time_mean'] / search_results[0]['search_time_mean']
    print(f"Модель {name_a} выполняет поиск в {speedup:.1f} раз быстрее.")
