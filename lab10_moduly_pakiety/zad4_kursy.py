
"""Lab 10 – Zadanie 4 (☆, dodatkowe): Kursy walut z API Narodowego Banku Polskiego."""

URL = "https://api.nbp.pl/api/exchangerates/rates/a/{code}/?format=json"


def fetch_json(url):
    """Pobiera JSON spod podanego adresu."""
    import requests
    return requests.get(url, timeout=10).json()


def parse_rate(data):
    """Zwraca krotkę (kod, data, kurs średni)."""
    code = data["code"]
    day = data["rates"][0]["effectiveDate"]
    mid = data["rates"][0]["mid"]

    return code, day, mid


def get_rate(code, fetch=fetch_json):
    """Pobiera i parsuje kurs waluty."""
    url = URL.format(code=code.lower())
    data = fetch(url)

    return parse_rate(data)


def convert_pln(amount_pln, rate):
    """Oblicza, ile waluty kupisz za podaną kwotę PLN."""
    return amount_pln / rate


if __name__ == "__main__":
    code, day, mid = get_rate(input("Kod waluty (np. EUR): "))
    print(f"1 {code} = {mid} PLN (kurs średni NBP z {day})")
