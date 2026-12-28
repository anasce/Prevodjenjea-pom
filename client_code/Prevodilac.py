def probudi_server():
    # Ova funkcija namjerno ne radi ništa.
    # Samim tim što je klijent pozove, Anvil mora da podigne Python i učita cijeli ovaj modul u memoriju.
    pass
 
def ijekavizuj_tekst(tekst):
    try:
        return prevedi_cijeli_tekst(tekst)
    except Exception:
        return tekst

           
