import os
import json
import re

def clean_and_replace(text, replacements):
    """
    Выполняет глубокую очистку текста и замену терминов с использованием регулярных выражений.
    """
    # 1. Дополнительная очистка от технического мусора MediaWiki
    lines = []
    garbage_patterns = [
        r'Image Gallery',
        r'display:none',
        r'is within the scope of the Article Formatting Project',
        r'Please expand the article',
        r'^Information$',
        r'^Character$',
        r'^Model$',
        r'^Anime$',
        r'^Manga$',
        r'^Background$',
        r'^Etymology$',
        r'^Japanese Name:',
        r'^Romanized Name:',
        r'^English Name:',
        r'^First Appearance:',
        r'^Age:',
        r'^Birthday:',
        r'^Japanese VA:',
        r'^English VA:',
        r'^Affiliated:',
        r'^Alignment:',
        r'^Occupation:',
        r'Maiko Nishioka',
        r'Naoko Yamada',
        r'Tanigami Maiko',
        r'Arawi Keiichi'
    ]
    
    for line in text.split('\n'):
        line = line.strip()
        if not line:
            continue
        
        # Пропускаем строки, соответствующие мусорным паттернам
        if any(re.search(pattern, line, re.IGNORECASE) for pattern in garbage_patterns):
            continue
            
        # Пропускаем слишком короткие строки с цифрами (остатки сносок)
        if line.isdigit() and len(line) < 3:
            continue
            
        lines.append(line)
    
    cleaned_text = '\n'.join(lines)
    
    # 2. Замена терминов
    # Сортируем ключи по длине, чтобы "Nano Shinonome" заменялся раньше, чем "Nano"
    sorted_keys = sorted(replacements.keys(), key=len, reverse=True)
    
    for key in sorted_keys:
        value = replacements[key]
        # Используем \b для границ слов, если ключ начинается/заканчивается на букву/цифру
        # Это предотвратит замену "Mio" внутри "Million"
        start_boundary = r'\b' if key[0].isalnum() else ''
        end_boundary = r'\b' if key[-1].isalnum() else ''
        
        pattern = re.compile(start_boundary + re.escape(key) + end_boundary, re.IGNORECASE)
        cleaned_text = pattern.sub(value, cleaned_text)
        
    return cleaned_text

def main():
    current_dir = os.path.dirname(os.path.abspath(__file__))
    replacements_file = os.path.join(current_dir, "replacements.json")
    
    # Пути внутри Docker (согласно compose.yml)
    input_dir = os.path.join(current_dir, "data")
    output_dir = os.path.join(current_dir, "knowledge-base")
    
    # Совместимость с локальным запуском
    if not os.path.exists(input_dir):
        input_dir = os.path.abspath(os.path.join(current_dir, "../../2-data-acquisition/mediawiki-downloader/data"))
    if not os.path.exists(output_dir) and not os.path.isabs(output_dir):
        potential_local_output = os.path.abspath(os.path.join(current_dir, "../../knowledge-base"))
        if os.path.exists(os.path.dirname(potential_local_output)):
            output_dir = potential_local_output
            
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        
    if not os.path.exists(replacements_file):
        print(f"Файл {replacements_file} не найден!")
        return
        
    with open(replacements_file, "r", encoding="utf-8") as f:
        replacements = json.load(f)
        
    if not os.path.exists(input_dir):
        print(f"Входная директория {input_dir} не найдена!")
        return
        
    files = [f for f in os.listdir(input_dir) if f.endswith('.txt')]
    print(f"Начинаем обработку {len(files)} файлов с глубокой очисткой...")
    
    for i, filename in enumerate(files, 1):
        input_path = os.path.join(input_dir, filename)
        
        # Определяем новое имя файла
        new_filename = filename
        sorted_keys = sorted(replacements.keys(), key=len, reverse=True)
        for key in sorted_keys:
            # Для имен файлов заменяем без учета регистра, но проще сделать через re.sub
            pattern = re.compile(re.escape(key), re.IGNORECASE)
            new_filename = pattern.sub(replacements[key], new_filename)
        
        output_path = os.path.join(output_dir, new_filename)
        print(f"[{i}/{len(files)}] {filename} -> {new_filename}")
        
        with open(input_path, "r", encoding="utf-8") as f:
            content = f.read()
            
        processed_content = clean_and_replace(content, replacements)
        
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(processed_content)

if __name__ == "__main__":
    main()
