
"""Lab 09 – Zadanie 5 (☆, dodatkowe): Menedżer plików (pathlib)."""
from pathlib import Path


def find_by_extension(folder, extension):
    """Posortowana lista nazw plików z danym rozszerzeniem."""
    folder = Path(folder)
    extension = extension.lower()

    if not extension.startswith("."):
        extension = "." + extension

    files = []

    for p in folder.iterdir():
        if p.is_file() and p.suffix.lower() == extension:
            files.append(p.name)

    return sorted(files)


def organize(folder):
    """Przenosi pliki do podfolderów według rozszerzenia."""
    folder = Path(folder)
    result = {}

    for p in folder.iterdir():
        if p.is_file():
            extension = p.suffix.lower().lstrip(".")

            if not extension:
                extension = "inne"

            destination = folder / extension
            destination.mkdir(exist_ok=True)

            p.rename(destination / p.name)

            result[extension] = result.get(extension, 0) + 1

    return result
