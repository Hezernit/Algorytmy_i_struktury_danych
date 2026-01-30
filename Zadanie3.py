def WskażPowtórki(liczby):

    # za mało elementów na dwie trójki
    if len(liczby) < 6:
        return (-1, -1)

    sums = {}  # suma → indeks pierwszej trójki

    for i in range(len(liczby) - 2):
        s = liczby[i] + liczby[i+1] + liczby[i+2]

        if s in sums:
            return (sums[s], i)

        sums[s] = i

    return (-1, -1)

tab = [1, 2, 3, 4, 5, 5, 55, 4, 3, 3, 2, 4, 5, 5]
print(WskażPowtórki(tab))
