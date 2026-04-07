print("Math Suite:\n")

print("1. Sprawdź liczbę (pierwsza / złożona)")
print("2. Fibonacci")
print("3. Trójkąt Pascala")
print("4. Suma cyfr liczby")
print("5. Liczby nieparzyste od 1 do n")
print("6. Generator tablic")
print("\n")

wybor = int(input("Wybierz jedną z opcji 1-6: "))
print("\n")


if wybor == 1:
    print("Wybrałeś: Sprawdź liczbę czy jest pierwsza/złożona")

    n = int(input("Podaj liczbę: "))

    if n <= 1:
        print("To nie jest liczba pierwsza ani złożona")
    else:
        jest_pierwsza = True

        for x in range(2, n):
            if n % x == 0:
                jest_pierwsza = False
                print("Liczba",n,"jest złożona, dzielnik liczby:", x)
                break

        if jest_pierwsza:
            print("Liczba pierwsza")


elif wybor == 2:
    print("Wybrałeś: Fibonacci")

    n = int(input("Ile elementów ciągu: "))

    a = 0
    b = 1

    for i in range(n):
        print(a, end=" ")
        a, b = b, a + b


elif wybor == 3:
    print("Wybrałeś: Trójkąt Pascala")

    rows = int(input("Podaj liczbę wierszy: "))

    trojkat = [[1]]

    for i in range(1, rows):
        wczesniejszy = trojkat[i - 1]
        nowy = [1]

        for j in range(len(wczesniejszy) - 1):
            nowy.append(wczesniejszy[j] + wczesniejszy[j + 1])

        nowy.append(1)
        trojkat.append(nowy)

    for rzad in trojkat:
        print(rzad)


elif wybor == 4:
    print("Wybrałeś: Suma cyfr liczby")

    n = int(input("Podaj liczbę (np. 12345): "))
    suma = 0

    temp = abs(n)

    while temp > 0:
        suma += temp % 10
        temp = temp // 10

    print("Suma cyfr:", suma)


elif wybor == 5:
    print("Wybrałeś: Liczby nieparzyste od 1 do n")

    n = int(input("Podaj n: "))

    liczby = []

    for i in range(1, n + 1):
        if i % 2 != 0:
            liczby.append(i)

    print("Nieparzyste:", liczby)

    liczby.reverse()
    print("Odwrotnie:", liczby)


elif wybor == 6:
    print("Wybrałeś: Generator tablic")

    import random

    size = int(input("Podaj rozmiar tablicy: "))
    a = int(input("Podaj dolną granicę (a): "))
    b = int(input("Podaj górną granicę (b): "))

    tablica = []

    for i in range(size):
        tablica.append(random.randint(a, b))

    print("Twoja wylosowana tablica:", tablica)

else:
    print("Nie ma takiej opcji, wybierz od 1 do 6!")