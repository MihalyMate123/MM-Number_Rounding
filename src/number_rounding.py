def round_number(szam,tizedes):
    szam=float(szam)
    if tizedes == 0:
        return round(szam)
    return round(szam,tizedes)
