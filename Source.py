import re
from collections import Counter


def run():
    print("Введите строку: ")
    text = input()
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
    get_occurrence_of_words(dictionary)
    print(f"Введите топ (число) часто используемых слов:")
    top = int(input())
    print(f"Часто используемые слова: {get_frequently_used_words(dictionary, top)}")
    print(f"Кол-во уникальных слов: {len(dictionary)}")
    print("Введите искомое слово:")
    word = input()
    is_exist(set_words, word)

#получить список из слов
def get_list_of_words(text) -> list[str]:
    return [word.lower() for word in re.findall(r"[А-Я\bа-яё]+", text)]

#получить словарь из слов/кол-вом вхождений
def get_dict_of_words(words: list[str]) -> Counter:
    return Counter(words)

#получить список из предложений
def get_list_of_sentences(text):
    return re.split(r"[.!?]+\s", text)

#получить самое длинное слово
def get_longest_word(words):
    return max(words, key=len)

#получить самое короткое слово
def get_shortest_word(words):
    return min(words, key=len)

#получить статистику встречаемости слов
def get_occurrence_of_words(dictionary):
    for word in dictionary:
        print(f"{word}: {dictionary[word]}")
    pass

#получить топ часто используемых слов
def get_frequently_used_words(dictionary, top):
    return sorted(dictionary.items(), key=lambda word: word[1], reverse=True)[0:top]

def is_exist(words, word):
    if word in words:
        print(f"Да, слово '{word}' присутствует")
    else:
        print(f"Нет, слово '{word}' отсутствует")