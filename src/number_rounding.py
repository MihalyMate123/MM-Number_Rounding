def round_number(szam,tizedes):
    szam=float(szam)
    if tizedes == 0:
        return str(round(szam))
    return str(round(szam,tizedes))
