def load_prohibited_words(filepath="prohibited.txt"):
    prohibited_words = []

    try:
        with open(filepath, "r", encoding="utf-8") as file:
            for line in file:
                word = line.strip().lower()
                if word:
                    prohibited_words.append(word)
    except FileNotFoundError:
        print(f"Arquivo {filepath} não encontrado.")
    
    return prohibited_words
