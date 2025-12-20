def iven(liczba) -> bool:
    return (liczba % 2) == 0

x= input("Podaj liczbę: ")

if not iven(int(x)):
    print(str(x) + ' - Liczba pazysta')
else:
    print(str(x) + ' - Liczba nieparzysta')