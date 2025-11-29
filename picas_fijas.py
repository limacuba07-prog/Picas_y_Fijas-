# juego de picas y fijas
import random

print("Hola, este es el juego picas y fijas")
print("Son 4 numeros del 1 al 9 no se repiten porque no se debe")

# Un numero umero secreto
def hacer_numero():
    lista = ["1","2","3","4","5","6","7","8","9"]
    random.shuffle(lista)
    num = lista[0] + lista[1] + lista[2] + lista[3]
    return num

# cuento picas y fijas
def contar_pf(sec, inp):
    p = 0
    f = 0
    for i in range(4):
        if inp[i] == sec[i]:
            f += 1
        elif inp[i] in sec:
            p += 1
    return p, f

j1 = hacer_numero()
j2 = hacer_numero()
turno = 1

while True:
    if turno == 1:
        print("turno jugador 1")
        x = input("inserta 4 numeros: ")
        while len(x) != 4 or "0" in x or len(set(x)) != 4:
            print("no sirve, haz otro")
            x = input("otra vez: ")
        p, f = contar_pf(j2, x)
        print("picas", p, "fijas", f)
        if f == 4:
            print("gano j1 el numero era", j2)
            break
        turno = 2
    else:
        print("turno jugador 2")
        x = input("inserta 4 numeros: ")
        while len(x) != 4 or "0" in x or len(set(x)) != 4:
            print("no sirve, haz otro")
            x = input("otra vez: ")
        p, f = contar_pf(j1, x)
        print("picas", p, "fijas", f)
        if f == 4:
            print("gano j2 el numero era", j1)
            break
        turno = 1

print("Fin del juego")
