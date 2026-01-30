def znajdz_powtarzajace_trojki(tab):
    if len(tab) < 6:
        return None  # za mało elementów na dwie trójki

    sums = {}  # suma → indeks pierwszej trójki

    for i in range(len(tab) - 2):
        s = tab[i] + tab[i + 1] + tab[i + 2]

        if s in sums:
            return (sums[s], i)  # pierwsza powtórka

        sums[s] = i

    return None


tab = [1, 2, 3, 4, 5, 5, 55, 4, 3, 3, 2, 4, 5, 5]
print(znajdz_powtarzajace_trojki(tab))
