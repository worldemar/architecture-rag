import os
import json
import requests
from bs4 import BeautifulSoup
import re

def clean_html(html_content):
    """
    Очищает HTML-контент от лишних элементов MediaWiki (инфобоксы, навигация, ссылки [править]).
    """
    soup = BeautifulSoup(html_content, 'html.parser')
    
    # Удаляем инфобоксы, таблицы и навигационные шаблоны
    # Добавляем классы уведомлений (ambox, asbox, notice)
    classes_to_remove = [
        'infobox', 'navbox', 'toc', 'mw-editsection', 'reference', 
        'ambox', 'asbox', 'notice', 'hatnote', 'side-box'
    ]
    for element in soup.find_all(['table', 'div', 'span'], class_=classes_to_remove):
        element.decompose()
    
    # Удаляем картинки и подписи к ним
    for figure in soup.find_all(['figure', 'figcaption', 'img', 'audio']):
        figure.decompose()

    # Извлекаем текст
    text = soup.get_text(separator='\n')
    
    # Чистим текст с помощью регулярных выражений
    # 1. Удаляем сноски типа [1], [2], [источник]
    text = re.sub(r'\[\d+\]', '', text)
    text = re.sub(r'\[edit\]', '', text)
    
    # 2. Чистим строки
    lines = []
    for line in text.split('\n'):
        line = line.strip()
        # Пропускаем пустые строки, строки из одних знаков препинания или слишком короткие технические обрывки
        if not line or line in ['[', ']', '[]', '|']:
            continue
        # Пропускаем служебные фразы вики (опционально, можно расширить)
        if "Please expand the article" in line or "within the scope of the Article Formatting Project" in line:
            continue
        lines.append(line)
        
    return '\n'.join(lines)

def download_page(title, base_url="https://nichijou.fandom.com/api.php"):
    """
    Загружает контент страницы через MediaWiki API (action=parse).
    """
    params = {
        "action": "parse",
        "page": title,
        "format": "json",
        "prop": "text",
        "redirects": 1
    }
    
    try:
        response = requests.get(base_url, params=params)
        response.raise_for_status()
        data = response.json()
        
        if "error" in data:
            print(f"Ошибка при загрузке '{title}': {data['error']['info']}")
            return None
            
        html_content = data["parse"]["text"]["*"]
        return clean_html(html_content)
        
    except Exception as e:
        print(f"Ошибка сети при загрузке '{title}': {e}")
        return None

def main():
    # Пути
    current_dir = os.path.dirname(os.path.abspath(__file__))
    pages_file = os.path.join(current_dir, "pages.json")
    data_dir = os.path.join(current_dir, "data")
    
    if not os.path.exists(data_dir):
        os.makedirs(data_dir)
        
    # Загружаем список страниц
    if not os.path.exists(pages_file):
        print(f"Файл {pages_file} не найден!")
        return
        
    with open(pages_file, "r", encoding="utf-8") as f:
        pages = json.load(f)
        
    print(f"Начинаем загрузку {len(pages)} страниц...")
    
    for i, title in enumerate(pages, 1):
        filename = re.sub(r'[\\/*?:"<>|]', "_", title) + ".txt"
        file_path = os.path.join(data_dir, filename)
        
        print(f"[{i}/{len(pages)}] Загружаем: {title}...", end=" ", flush=True)
        
        content = download_page(title)
        
        if content:
            with open(file_path, "w", encoding="utf-8") as f:
                f.write(content)
            print("Готово.")
        else:
            print("Пропущено.")

if __name__ == "__main__":
    main()
