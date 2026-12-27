import json
import re
from builtins import len
from collections import Counter


def run():
    #ввод номера команды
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
    #выполнение команды 2
    else:
        while True:
            try:
                print("Введите имя/путь к файлу: ")
                path = input()
                if path != '':
                    text = get_text_from_file(path)
                    if text.strip() != '':
                        break
                    else:
                        print("Файл пуст")
            except OSError as e:
                print(f"Сведение о ошибке: {e.strerror}")
    words = get_list_of_words(text)
    dictionary = get_dict_of_words(words)
    set_words = set(words)
    sentences = get_list_of_sentences(text)
    count_of_symb = len(text)
    count_of_words = len(words)
    count_of_sentences = len(sentences)
    print(f"Кол-во символов: {count_of_symb}")
    print(f"Кол-во слов: {count_of_words}")
    print(f"Кол-во предложений: {count_of_sentences}")
    longest_word = get_longest_word(words)
    print(f"Самое длинное слово: {longest_word}")
    shortest_word = get_shortest_word(words)
    print(f"Самое короткое слово: {shortest_word}")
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
    frequently_used_words = get_frequently_used_words(dictionary, top)
    print(f"Часто используемые слова: {frequently_used_words}")
    count_of_uniq_words = len(dictionary)
    print(f"Кол-во уникальных слов: {count_of_uniq_words}")
    while True:
        print("Введите искомое слово:")
        word = input()
        if word != '': break
    flag = is_exist(set_words, word)
    if flag:
        print(f"Да, слово '{word}' присутствует")
    else:
        print(f"Нет, слово '{word}' отсутствует")
    while True:
        print("Введите искомое слово (поиск через рег. выражение):")
        word = input()
        if word != '': break
    re_search(text, word)
    to_json = {
        'исходный текст': text,
        'кол-во символов': count_of_symb,
        'кол-во слов': count_of_words,
        'кол-во предложений': count_of_sentences,
        'самое длинное слово': longest_word,
        'самое короткое слово': shortest_word,
        'статистика встречаемости слова': dictionary,
        f'топ {top} часто используемых слов': frequently_used_words,
        'кол-во уникальных слов': count_of_uniq_words,
        f'присутствует ли слово \'{word}\' в тексте': flag,
    }
    write_to_json("statistics.json", to_json)

#получить список из слов
def get_list_of_words(text) -> list[str]:
    return [word.lower() for word in re.findall(r"[а-яёa-z]+", text, re.IGNORECASE)]

#получить словарь из слов/кол-вом вхождений
def get_dict_of_words(words: list[str]) -> Counter:
    return Counter(words)

#получить список из предложений
def get_list_of_sentences(text):
    return [
        sentence
        for sentence in re.split(r"[.!?]+", text)
        if sentence.strip()
    ]

#получить самое длинное слово
def get_longest_word(words):
    return max(words, key=len, default=None)

#получить самое короткое слово
def get_shortest_word(words):
    return min(words, key=len, default=None)

#напечатать статистику встречаемости слов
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
        matches = re.findall(word, text, re.IGNORECASE)
        if searched_word is not None:
            print(f"Да, слово '{word}' присутствует\n"
                  f"старт. позиция: {searched_word.start() + 1}")
            print(f"Кол-во вхождений в тексте: {len(matches)}")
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

def write_to_json(path, data):
    with open(path, 'w', encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, sort_keys=True, indent=10)