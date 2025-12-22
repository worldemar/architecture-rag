import os
import time
import json
import argparse
from langchain_community.document_loaders import TextLoader, DirectoryLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma

# Настройка путей
KNOWLEDGE_BASE_DIR = "/app/knowledge-base"
INDEX_SAVE_PATH = "/app/index/chroma_db"
STATS_PATH = "/app/index/stats.json"
MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"

def get_embeddings():
    return HuggingFaceEmbeddings(
        model_name=MODEL_NAME,
        model_kwargs={'device': 'cpu'},
        encode_kwargs={'normalize_embeddings': False}
    )

def build_index():
    if not os.path.exists(KNOWLEDGE_BASE_DIR):
        print(f"Ошибка: Директория {KNOWLEDGE_BASE_DIR} не найдена.")
        return

    # Очистка старого индекса перед сборкой - иначе можно словить дубликаты в индексе!
    if os.path.exists(INDEX_SAVE_PATH):
        print(f"Очистка старого индекса в {INDEX_SAVE_PATH}...")
        import shutil
        shutil.rmtree(INDEX_SAVE_PATH)

    print(f"Загрузка документов из {KNOWLEDGE_BASE_DIR}...")
    loader = DirectoryLoader(KNOWLEDGE_BASE_DIR, glob="**/*.txt", loader_cls=TextLoader)
    documents = loader.load()
    print(f"Загружено документов: {len(documents)}")

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=100,
        add_start_index=True,
    )
    chunks = text_splitter.split_documents(documents)
    
    # Обогащение метаданных: добавляем заголовок и уникальный ID чанка
    for i, chunk in enumerate(chunks):
        source_path = chunk.metadata.get('source', '')
        filename = os.path.basename(source_path)
        chunk.metadata['title'] = filename.replace('.txt', '')
        chunk.metadata['chunk_id'] = f"{i}"
    
    print(f"Создано чанков: {len(chunks)}")

    print(f"Инициализация модели и индексация в Chroma DB...")
    start_time = time.time()
    
    vectorstore = Chroma.from_documents(
        documents=chunks,
        embedding=get_embeddings(),
        persist_directory=INDEX_SAVE_PATH
    )
    
    duration = time.time() - start_time
    print(f"Индексация завершена за {duration:.2f} секунд.")

    stats = {
        "model": MODEL_NAME,
        "chunks_count": len(chunks),
        "duration_seconds": duration,
        "db_type": "Chroma"
    }
    with open(STATS_PATH, "w", encoding="utf-8") as f:
        json.dump(stats, f, ensure_ascii=False, indent=4)

def run_query(query_text):
    if not os.path.exists(INDEX_SAVE_PATH):
        print(f"Ошибка: Индекс не найден в {INDEX_SAVE_PATH}. Сначала запустите сборку (--build).")
        return

    print(f"Загрузка индекса и поиск по запросу: {query_text}")
    vectorstore = Chroma(
        persist_directory=INDEX_SAVE_PATH,
        embedding_function=get_embeddings()
    )
    
    results = vectorstore.similarity_search(query_text, k=3)
    
    print(f"\nНайдено результатов: {len(results)}")
    for i, doc in enumerate(results, 1):
        source = doc.metadata.get('source', 'unknown')
        title = doc.metadata.get('title', 'unknown')
        chunk_id = doc.metadata.get('chunk_id', 'unknown')
        start_index = doc.metadata.get('start_index', 'unknown')
        
        result_header = f"--- Результат {i} | {title} (ID: {chunk_id}, Pos: {start_index}) ---"
        result_header += "-" * (120 - len(result_header))
        print(f"\n\n{result_header}")
        print(f"Источник: {source}")
        print("-" * 120)
        print(doc.page_content)
        print("-" * 120)
        

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--build", action="store_true", help="Build the vector index")
    parser.add_argument("--query", type=str, help="Query the vector index")
    args = parser.parse_args()

    if not os.path.exists("/app/index"):
        os.makedirs("/app/index")

    if args.build:
        build_index()
    elif args.query:
        run_query(args.query)
    else:
        build_index()
