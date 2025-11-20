import tictactoe
lista = [" "," "," "," "," "," "," "," "," "]
vegevan_e = False

while vegevan_e == False:
    tictactoe.kiir(lista)   
    lista = tictactoe.geplepes(lista)
    lista = tictactoe.felhasznalo(lista)
    vegevan_e = tictactoe.ellenorzes(lista)