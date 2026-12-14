import re

# Українська та англійська абетки
UKRAINIAN_ALPHABET = "абвгґдеєжзиіїйклмнопрстуфхцчшщьюя"
ENGLISH_ALPHABET = "abcdefghijklmnopqrstuvwxyz"


# Функція сортування слів
def sort_words(words):
    def sort_key(word):
        word_lower = word.casefold()

        # Визначаємо мову слова
        if word_lower[0] in UKRAINIAN_ALPHABET:
            alphabet = UKRAINIAN_ALPHABET
            language_order = 0
        else:
            alphabet = ENGLISH_ALPHABET
            language_order = 1

        # Формуємо ключ сортування
        letter_order = tuple(
            alphabet.index(char) if char in alphabet else -1
            for char in word_lower
        )

        return language_order, letter_order

    return sorted(words, key=sort_key)


# Читання тексту з файлу
with open("input.txt", "r", encoding="utf-8") as file:
    text = file.read()

# Виведення початкового тексту
print("Початковий текст:")
print(text)

# Отримання всіх слів із тексту
words = re.findall(
    r"[^\W\d_]+(?:_[^\W\d_]+)*",
    text,
    flags=re.UNICODE
)

# Виведення початкового списку слів
print("\nВхідний список слів:")
print(words)

# Сортування слів
sorted_words = sort_words(words)

# Виведення відсортованого списку
print("\nВідсортований список:")
print(sorted_words)
