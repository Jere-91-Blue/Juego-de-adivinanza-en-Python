import random

nro_a_adivinar = random.randint(0,100)
cant_intentos = 0
cant_max_intentos = 5
adivinado = False

print("¡Bienvenido al juego de adivinar el nro. secreto!")

while not adivinado and cant_intentos < cant_max_intentos:
    numero = int(input("Introduce un nro del 1 al 100: "))

    if numero == nro_a_adivinar:
        print("¡Felicidades, acertaste el nro.!")
        adivinado = True
        break
    elif numero > nro_a_adivinar:
        print("El nro. no es correcto, el mismo debe ser menor")
        adivinado = False
    else :
        print("El nro. no es correcto, el mismo debe ser mayor")
        adivinado = False
    cant_intentos += 1

if not cant_intentos < cant_max_intentos:
    print("¡GAME OVER, no adivinaste en los 5 intentos!")

