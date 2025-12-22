import os
import sys
import signal
import argparse
import re
from langchain_huggingface import HuggingFaceEmbeddings, HuggingFacePipeline
from langchain_chroma import Chroma
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnablePassthrough
from transformers import AutoTokenizer, AutoModelForCausalLM, pipeline

# Настройка путей
INDEX_SAVE_PATH = "/app/index/chroma_db"
EMBED_MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"
LLM_MODEL_NAME = "Qwen/Qwen2.5-0.5B-Instruct"

# Дефолтные шаблоны
DEFAULT_FEW_SHOT = """
Example 1 (Term exists):
Context: Root Architect is a child prodigy who created Unit N-42.
Question: Who is Root Architect?
Answer: Reasoning: 1. Search context for 'Root Architect'. 2. Found it says he is a child prodigy and creator.
Result: Root Architect is a child prodigy and the creator of Unit N-42.
---
Example 2 (Term missing):
Context: The R&D Cluster is located in the city. Unit N-42 works there.
Question: What is an 'incrememberry'?
Answer: Reasoning: 1. Search context for 'incrememberry'. 2. The term 'incrememberry' is not mentioned in the provided text at all.
Result: I don't know.
---"""

DEFAULT_COT_INSTRUCTIONS = "Please think step by step. Start with your reasoning and end with 'Result:' on a NEW LINE before the final answer."

def get_embeddings():
    return HuggingFaceEmbeddings(
        model_name=EMBED_MODEL_NAME,
        model_kwargs={'device': 'cpu'},
        encode_kwargs={'normalize_embeddings': False}
    )

def get_llm():
    print(f"Загрузка LLM модели {LLM_MODEL_NAME}...")
    tokenizer = AutoTokenizer.from_pretrained(LLM_MODEL_NAME)
    model = AutoModelForCausalLM.from_pretrained(LLM_MODEL_NAME)
    
    pipe = pipeline(
        "text-generation",
        model=model,
        tokenizer=tokenizer,
        max_new_tokens=400,
        temperature=0.1,
        do_sample=True,
        repetition_penalty=1.2, # Немного увеличим для стабильности
        device="cpu",
        pad_token_id=tokenizer.eos_token_id,
        eos_token_id=tokenizer.eos_token_id,
    )
    return HuggingFacePipeline(pipeline=pipe)

def format_docs(docs):
    return "\n\n".join(doc.page_content for doc in docs)

class RAGBot:
    def __init__(self, few_shot_examples=DEFAULT_FEW_SHOT, cot_instructions=DEFAULT_COT_INSTRUCTIONS, raw_mode=False):
        self.raw_mode = raw_mode
        self.llm = get_llm()
        
        if not self.raw_mode:
            if not os.path.exists(INDEX_SAVE_PATH):
                print(f"Ошибка: Индекс не найден в {INDEX_SAVE_PATH}.")
                sys.exit(1)
            
            self.embeddings = get_embeddings()
            self.vectorstore = Chroma(
                persist_directory=INDEX_SAVE_PATH,
                embedding_function=self.embeddings
            )
            self.retriever = self.vectorstore.as_retriever(search_kwargs={"k": 10})
            
            # Ультра-строгий системный промпт
            template = f"""<|im_start|>system
You are a strict assistant for QuantumForge Software. 
RULES:
1. Answer ONLY using the provided context.
2. If the EXACT terms from the question are not in the context, say "I don't know".
3. NEVER invent or hallucinate information.
4. If you don't see the word from the question in the Context, the answer is "I don't know".

{few_shot_examples if few_shot_examples else "Example: If context mentions 'Blue' but question asks about 'Red', answer 'I don't know'."}
{cot_instructions}<|im_end|>
<|im_start|>user
Context:
{{context}}

Question: {{question}}<|im_end|>
<|im_start|>assistant
Reasoning:"""
            
            self.prompt = PromptTemplate.from_template(template)
            self.rag_chain = (
                {"context": self.retriever | format_docs, "question": RunnablePassthrough()}
                | self.prompt
                | self.llm
            )
        else:
            template = """<|im_start|>system
You are a helpful assistant. Answer the user's question to the best of your knowledge.<|im_end|>
<|im_start|>user
{question}<|im_end|>
<|im_start|>assistant
Answer:"""
            self.prompt = PromptTemplate.from_template(template)
            self.rag_chain = (
                {"question": RunnablePassthrough()}
                | self.prompt
                | self.llm
            )

    def ask(self, query):
        try:
            if not self.raw_mode:
                docs = self.retriever.invoke(query)
                print(f"\n[DEBUG] Поиск по запросу: '{query}'")
                print(f"[DEBUG] Найдено чанков: {len(docs)}")
                for i, doc in enumerate(docs):
                    source = doc.metadata.get('source', 'unknown')
                    print(f"[DEBUG] Chunk {i} source: {source}")

                if not docs:
                    return "Я не нашел информации по вашему запросу в базе знаний."

            response = self.rag_chain.invoke(query)
            
            if "<|im_start|>assistant" in response:
                response = response.split("<|im_start|>assistant")[-1].strip()
            
            if self.raw_mode:
                if "Answer:" in response:
                    response = response.split("Answer:")[-1].strip()
                if "<|im_end|>" in response:
                    response = response.split("<|im_end|>")[0].strip()
                return f"\n[RAW LLM RESPONSE]\n{response}"

            # Улучшенная логика парсинга
            full_response = response if response.startswith("Reasoning:") else "Reasoning: " + response
            
            # Отрезаем всё что после потенциального следующего хода
            full_response = full_response.split("<|im_end|>")[0].split("---")[0].split("User:")[0].strip()

            reasoning = ""
            result = full_response
            
            # Пробуем разделить на мысли и ответ
            # Ищем маркер Result или Answer
            match = re.search(r'(Result:|Answer:|Final Result:)', full_response, re.IGNORECASE)
            if match:
                marker = match.group(0)
                parts = full_response.split(marker)
                reasoning = parts[0].replace("Reasoning:", "").strip()
                result = parts[1].strip()
            else:
                # Если маркера нет, но есть несколько строк
                content = full_response.replace("Reasoning:", "").strip()
                lines = [l for l in content.split('\n') if l.strip()]
                if len(lines) > 1:
                    result = lines[-1].strip()
                    reasoning = '\n'.join(lines[:-1]).strip()
                else:
                    result = content
                    reasoning = "The model provided a direct answer without explicit reasoning steps."

            # Очистка результата от мусора
            result = re.sub(r'^(Reasoning:|Result:|Answer:|Final Result:)\s*', '', result, flags=re.IGNORECASE).strip()
            
            final_output = ""
            if reasoning:
                final_output += f"\n[THINKING]\n{reasoning}\n"
            final_output += f"\n[RESULT]\n{result}"
                
            return final_output
        except Exception as e:
            return f"Произошла ошибка: {str(e)}"

def signal_handler(sig, frame):
    print('\nБот завершает работу. До свидания!')
    sys.exit(0)

def start_repl(few_shot, cot, raw_mode):
    signal.signal(signal.SIGINT, signal_handler)
    
    few_shot_val = DEFAULT_FEW_SHOT if few_shot else ""
    cot_val = DEFAULT_COT_INSTRUCTIONS if cot else ""
    
    bot = RAGBot(few_shot_examples=few_shot_val, cot_instructions=cot_val, raw_mode=raw_mode)

    print("-" * 120)
    if raw_mode:
        print("RAW LLM Бот готов к работе! (БЕЗ использования индекса)")
    else:
        print("RAG Бот QuantumForge Software готов к работе!")
        print(f"Конфигурация: Few-shot={'ON' if few_shot else 'OFF'}, CoT={'ON' if cot else 'OFF'}")
    print("-" * 120)
    
    while True:
        try:
            user_input = input("\nВы: ").strip()
            if user_input.lower() in ['exit', 'quit', 'выход']:
                break
            if not user_input:
                continue
            print("\nБот размышляет...")
            answer = bot.ask(user_input)
            print(f"\n{answer}")
        except EOFError:
            break
        except Exception as e:
            print(f"Ошибка: {e}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="QuantumForge RAG Bot")
    parser.add_argument("--fewshot", action="store_true", help="Enable few-shot examples")
    parser.add_argument("--cot", action="store_true", help="Enable chain-of-thought instructions")
    parser.add_argument("--raw", action="store_true", help="Run in raw mode without vector index")
    args = parser.parse_args()
    start_repl(few_shot=args.fewshot, cot=args.cot, raw_mode=args.raw)
