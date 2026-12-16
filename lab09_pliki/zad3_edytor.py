
"""Lab 09 – Zadanie 3 (★): Prosty edytor tekstu."""


def read_text(path):
    """Zwraca całą zawartość pliku albo "" gdy plik nie istnieje."""
    try:
        with open(path, "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        return ""


def append_line(path, line):
    """Dopisuje linię na końcu pliku (ze znakiem nowej linii "\n")."""
    with open(path, "a", encoding="utf-8") as f:
        f.write(line + "\n")


def line_count(path):
    """Liczba linii w pliku (0 dla nieistniejącego)."""
    text = read_text(path)
    return len(text.splitlines())


def replace_word(path, old, new):
    """Zamienia wszystkie wystąpienia tekstu old na new."""
    text = read_text(path)

    count = text.count(old)
    text = text.replace(old, new)

    with open(path, "w", encoding="utf-8") as f:
        f.write(text)

    return count


def main():
    path = input("Plik: ")
    while True:
        command = input("[p]okaż, [d]opisz, [z]amień, [k]oniec: ").strip().lower()
        if command == "p":
            print(read_text(path))
        elif command == "d":
            append_line(path, input("Tekst: "))
        elif command == "z":
            count = replace_word(path, input("Co: "), input("Na co: "))
            print(f"Zamieniono: {count}")
        elif command == "k":
            break


if __name__ == "__main__":
    main()
