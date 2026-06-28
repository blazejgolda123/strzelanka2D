import pygame


def policz_odleglosc(start,cel):
    a=abs(start[0]-cel[0])+abs(start[1]-cel[1])
    return a

def sprawdz_sasiadow(node):
    x, y = node["pos"]
    lista = []
    for dx, dy in [(0,30), (0,-30), (30,0), (-30,0)]:
        lista.append((x + dx, y + dy))
    return lista

def generuj_open_set(szerokosc=900, wysokosc=450, krok=30, przeszkody=None):

    if przeszkody is None:
        przeszkody=set()
    open_set = []

    for y in range(0, wysokosc, krok):
        for x in range(0, szerokosc, krok):
            if (x, y) in przeszkody:
                continue
            open_set.append({
                "pos": (x, y),
                "g": 999,
                "h": 0,
                "f": 999,
                "czy_sasiad": False,
                "state": True,
                "biezacy": False,
                "from": None
            })

    return open_set

def algorytm(start,cel, open_set):
    route=[]
    start["state"]=False
    biezacy=start
    while(cel["biezacy"]==False):
        lista=sprawdz_sasiadow(biezacy)
        for punkt in open_set:
            for l in lista:
                if l==punkt["pos"] and punkt["state"]==True:
                    punkt["czy_sasiad"]=True
        for punkt in open_set:
            if punkt["czy_sasiad"]==True:
                nowe_g=biezacy["g"]+30
                if nowe_g<punkt["g"]:
                    punkt["g"]=nowe_g
                    punkt["h"]=policz_odleglosc(punkt["pos"], cel["pos"])
                    punkt["f"]=punkt["g"]+punkt["h"]
                    punkt["from"]=biezacy["pos"]
        biezacy = min(
            (p for p in open_set if p["state"] == True),
            key=lambda p: p["f"]
        )
        for punkt in open_set:
            punkt["czy_sasiad"] = False
            punkt["biezacy"] = False
        biezacy["biezacy"] = True
        biezacy["state"] = False
    while biezacy is not None:
        route.append(biezacy["pos"])
        parent_pos=biezacy["from"]
        if parent_pos is None:
            biezacy = None
        else:
            biezacy= next((p for p in open_set if p["pos"] == parent_pos), None)
    route.reverse()
    return route

#print(algorytm(open_set[0],open_set[8]))