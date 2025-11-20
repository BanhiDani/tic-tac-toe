import random
#lista = [" "," "," "," "," "," "," "," "," "]


def felhasznalo(lista):
    bekerx = int(input("Adjad meg az x pozíciót(1, 2, 3)"))
    bekery = str(input("Adjad meg az y pozíciót(a, b, c)"))
    while not(bekerx == 1 or bekerx == 2 or bekerx == 3 or bekery == "a" or bekery == "b" or bekery == "c"):
        print("Nem létező pozíciót adtál meg")
        bekerx = int(input("Adjad meg az x pozíciót(1, 2, 3)"))
        bekery = str(input("Adjad meg az y pozíciót(a, b, c)"))

    sor = int(0)
    oszlop = int(0)
    if bekery == "a":
        sor = 0
    if bekery == "b":
        sor = 1
    if bekery == "c":
        sor = 2

    oszlop = bekerx - 1

    index = sor * 3 + oszlop 

    while not (lista[index] == " "):
        bekerx = int(input("Adjad meg az x pozíciót(1, 2, 3)"))
        bekery = str(input("Adjad meg az y pozíciót(a, b, c)"))
    
        sor = int(0)
    oszlop = int(0)
    if bekery == "a":
        sor = 0
    if bekery == "b":
        sor = 1
    if bekery == "c":
        sor = 2

    oszlop = bekerx - 1

    index = sor * 3 + oszlop 

    lista[index] = "X"
    return lista

#felhasznalo(lista)

def geplepes(lista):
    gep = random.randint(0, 8)
    while not (lista[gep] == " "):
        gep = random.randint(0, 8)

    lista[gep] = "O"
    return lista

#geplepes(lista)

def kiir(lista):
    print(lista[0], lista[1], lista[2],)
    print(lista[3], lista[4], lista[5],)
    print(lista[6], lista[7], lista[8],)

def ellenorzes(lista):
    vegevan_e = False
    x = 0


    """if ((lista[0] == "X" and lista[1] == "X" and lista[2] == "X") or (lista[3] == "X" and lista[4] == "X" and lista[5] == "X") or (lista[6] == "X" and lista[8] == "X" and lista[9] == "X") or (lista[0] == "X" and lista[4] == "X" and lista[8] == "X") or (lista[2] == "X" and lista[4] == "X" and lista[6] == "X") or (lista[0] == "X" and lista[3] == "X" and lista[6] == "X") or (lista[1] == "X" and lista[4] == "X" and lista[7] == "X") or (lista[2] == "X" and lista[5] == "X" and lista[8] == "X")):
            vegevan_e = 1            
    else:
        while lista[x] > 9:
            if lista[x] == " ":
                vegevan_e = 0
            else:
                vegevan_e = 3
            x += 1"""

    while x > 9:
        if lista[x] == " ":
            vegevan_e = True
        x += 1
    return vegevan_e

