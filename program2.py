from urllib.parse import unquote
import pyperclip

# Функція декодування інтернет-адреси
def decode_url(url):
    return unquote(url, encoding="utf-8")

# Отримання закодованої адреси
encoded_url = input("Введіть закодовану інтернет-адресу: ")

# Декодування адреси
decoded_url = decode_url(encoded_url)

# Виведення результату
print("\nПочаткова адреса:")
print(encoded_url)

print("\nДекодована адреса:")
print(decoded_url)

# Копіювання адреси в буфер обміну
try:
    pyperclip.copy(decoded_url)
    print("\nДекодовану адресу скопійовано в буфер обміну!")
except Exception as error:
    print("\nНе вдалося скопіювати адресу:", error)
