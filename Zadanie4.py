def sprawdz_nawiasy(napis):
    # zamykający : otwierający
    zamkniecia = {
        '”': '„',
        '>': '<',
        ')': '(',
        '}': '{'
    }

    otwarcia = set(zamkniecia.values())
    stos = []
    bledy = []

    for znak in napis:
        if znak in otwarcia:
            stos.append(znak)

        elif znak in zamkniecia:
            if not stos:
                bledy.append(f"Błąd: znak zamykający '{znak}' bez otwarcia.")
            else:
                top = stos.pop()
                if top != zamkniecia[znak]:
                    bledy.append(
                        f"Błąd: oczekiwano zamknięcia dla '{top}', a pojawił się '{znak}'."
                    )

    if stos:
        bledy.append("Błąd: niedomknięte nawiasy: " + ", ".join(stos))

    if bledy:
        return "\n".join(bledy)
    return "OK – wszystkie nawiasy poprawnie domknięte."


print(sprawdz_nawiasy(''))
