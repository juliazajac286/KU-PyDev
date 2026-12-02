# Lab 06 – Zadanie 5 (☆, dodatkowe): Wspólni znajomi
#
# Dwie linie: znajomi pierwszej i drugiej osoby (imiona oddzielone spacjami).
# Wypisz posortowane alfabetycznie, imiona po przecinku:
#     Wspólni: Ewa, Jan                        <- część wspólna (intersection, &)
#     Wszyscy: Ala, Ewa, Jan, Ola, Piotr       <- suma (union, |)
#     Tylko pierwszej osoby: Ala, Ola          <- różnica (difference, -)
#     Tylko jednej z osób: Ala, Ola, Piotr     <- różnica symetryczna (^)

# TODO: Twój kod poniżej

first = set(input().split())
second = set(input().split())

common = first & second
everyone = first | second
only_first = first - second
only_one = first ^ second

print(f"Wspólni: {', '.join(sorted(common))}")
print(f"Wszyscy: {', '.join(sorted(everyone))}")
print(f"Tylko pierwszej osoby: {', '.join(sorted(only_first))}")
print(f"Tylko jednej z osób: {', '.join(sorted(only_one))}")
