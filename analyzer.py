import re

def analyze_text(text):
    # Разделение на предложения
    sentences = re.split(r'[.!?]+', text)
    sentences = [s.strip() for s in sentences if s.strip()]
    
    # Подсчет слов
    words = re.findall(r'\b\w+\b', text.lower())
    
    return len(sentences), len(words)

def main():
    print("Анализатор предложений")
    print("Введите текст (для завершения введите пустую строку):")
    
    text = ""
    while True:
        line = input()
        if not line:
            break
        text += line + " "
    
    if not text.strip():
        print("Ошибка: Текст не введен.")
        return
    
    sentence_count, word_count = analyze_text(text)
    print(f"\nРезультаты анализа:")
    print(f"Количество предложений: {sentence_count}")
    print(f"Количество слов: {word_count}")

if __name__ == "__main__":
    main()
