def _izvuci_kontekst_prozor(tokeni, indeks):
    prozor = []
    brojac = 0
    for j in range(indeks - 1, -1, -1):
        tok = tokeni[j]
        if not tok:
            continue
        if j % 2 == 0:
            if "." in tok or "!" in tok or "?" in tok or "\n" in tok:
                break
        else:
            w_lat = cirilica_u_latinicu(tok) if ('\u0400' <= tok[0] <= '\u04ff') else tok
            prozor.append(w_lat.lower())
            brojac += 1
            if brojac >= 4:
                break

    brojac = 0
    for j in range(indeks + 1, len(tokeni)):
        tok = tokeni[j]
        if not tok:
            continue
        if j % 2 == 0:
            if "." in tok or "!" in tok or "?" in tok or "\n" in tok:
                break
        else:
            w_lat = cirilica_u_latinicu(tok) if ('\u0400' <= tok[0] <= '\u04ff') else tok
            prozor.append(w_lat.lower())
            brojac += 1
            if brojac >= 4:
                break

    return prozor
def probudi_server():
    # Ova funkcija namjerno ne radi ništa.
    # Samim tim što je klijent pozove, Anvil mora da podigne Python i učita cijeli ovaj modul u memoriju.
    pass
 
def ijekavizuj_tekst(tekst):
    try:
        return prevedi_cijeli_tekst(tekst)
    except Exception:
        return tekst

           
