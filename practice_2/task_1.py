"""Шифр Цезаря для русского и английского текста."""

ALPHABETS = (
    "abcdefghijklmnopqrstuvwxyz",
    "абвгдеёжзийклмнопрстуфхцчшщъыьэюя",
)


def shift_letter(letter: str, step: int) -> str:
    """Выбрать алфавит по букве и сдвинуть её, сохранив регистр."""
    for alphabet in ALPHABETS:
        for letters in (alphabet, alphabet.upper()):
            if letter in letters:
                position = (letters.index(letter) + step) % len(letters)
                return letters[position]
    return letter


def caesar_cipher(text: str, step: int, *, decrypt: bool = False) -> str:
    """Сдвинуть буквы текста; при расшифровке применить обратный сдвиг."""
    shift = -step if decrypt else step
    return "".join(shift_letter(letter, shift) for letter in text)


def main() -> None:
    try:
        step = int(input("Введите шаг: "))
    except ValueError:
        print("Шаг должен быть целым числом.")
        return

    text = input("Введите текст: ")
    mode = input("Что делаем? (1 — шифруем, 2 — расшифровываем): ").strip()
    if mode not in ("1", "2"):
        print("Выберите 1 или 2.")
        return

    print(caesar_cipher(text, step, decrypt=mode == "2"))


if __name__ == "__main__":
    main()
