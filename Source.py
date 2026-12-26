import re
from collections import Counter


def run():
    while True:
        try:
            print("Введите 1 чтобы ввести текст")
            print("Введите 2 чтобы получить текст из файла")
            number = input()
            if number == '1' or number == '2':
                command_number = int(number)
                break
        except ValueError as e:
            print(f"Сведение о ошибке: {e}")
    pass
    if command_number == 1:
        while True:
            print("Введите строку: ")
            text = input()
            if text != '': break
    else:
        while True:
            try:
                print("Введите имя/путь к файлу: ")
                path = input()
                if path != '':
                    if get_text_from_file(path) != '':
                        text = get_text_from_file(path)
                        break
                    else:
                        print("Файл пуст")
            except OSError as e:
                print(f"Сведение о ошибке: {e.strerror}")
    words = get_list_of_words(text)
    dictionary = get_dict_of_words(words)
    set_words = set(words)
    sentences = get_list_of_sentences(text)
    print(f"Кол-во символов: {len(text)}")
    print(f"Кол-во слов: {len(words)}")
    print(f"Кол-во предложений: {len(sentences)}")
    print(f"Самое длинное слово: {get_longest_word(words)}")
    print(f"Самое короткое слово: {get_shortest_word(words)}")
    print("Статистика встречаемости:")
    print_occurrence_of_words(dictionary)
    while True:
        try:
            print(f"Введите топ (число) часто используемых слов:")
            number = input()
            if number != '' and number.isdigit():
                top = int(number)
                break
        except ValueError as e:
            print(f"Сведения о ошибке: {e}")
    print(f"Часто используемые слова: {get_frequently_used_words(dictionary, top)}")
    print(f"Кол-во уникальных слов: {len(dictionary)}")
    while True:
        print("Введите искомое слово:")
        word = input()
        if word != '': break
    if is_exist(set_words, word):
        print(f"Да, слово '{word}' присутствует")
    else:
        print(f"Нет, слово '{word}' отсутствует")
    while True:
        print("Введите искомое слово (поиск через рег. выражение):")
        word = input()
        if word != '': break
    re_search(text, word)

#получить список из слов
def get_list_of_words(text) -> list[str]:
    return [word.lower() for word in re.findall(r"[а-яёa-z]+", text, re.IGNORECASE)]

#получить словарь из слов/кол-вом вхождений
def get_dict_of_words(words: list[str]) -> Counter:
    return Counter(words)

#получить список из предложений
def get_list_of_sentences(text):
    return re.split(r"[.!?]+\s|[.!?]+", text)

#получить самое длинное слово
def get_longest_word(words):
    return max(words, key=len)

#получить самое короткое слово
def get_shortest_word(words):
    return min(words, key=len)

#получить статистику встречаемости слов
def print_occurrence_of_words(dictionary):
    for word in dictionary:
        print(f"{word}: {dictionary[word]}")
    pass

#получить топ часто используемых слов
def get_frequently_used_words(dictionary, top):
    return sorted(dictionary.items(), key=lambda word: word[1], reverse=True)[0:top]

#проверить существует ли слово
def is_exist(words, word):
    return word in words

#поиск слова в тексте через рег. выражение
def re_search(text, word):
    try:
        searched_word = re.search(word, text.lower())
        if searched_word is not None:
            print(f"Да, слово '{word}' присутствует\n"
                  f"старт. позиция: {searched_word.start() + 1}")
            print(f"Кол-во вхождений в тексте: {get_occurrence_of_word(word, get_dict_of_words(get_list_of_words(text)))}")
        else:
            print(f"Нет, слово '{word}' отсутствует")
    except re.error as e:
        print(f"Некорректное регулярное выражение: {e}")

#получить текст из файла
def get_text_from_file(path):
    with open(path, 'r', encoding="utf-8") as f:
        return f.read()

#получить кол-во вхождений конкретного слова
def get_occurrence_of_word(word, d: dict) -> int:
    return d[word]