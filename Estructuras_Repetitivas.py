print("--- BIENVENIDO A LA ARENA ---")

# Nombre del jugador
nombre = input("Nombre del Gladiador: ")

while nombre == "" or not nombre.isalpha():
    print("Error: Solo se permiten letras.")
    nombre = input("Nombre del Gladiador: ")

# Variables iniciales
vida_jugador = 100
vida_enemigo = 100
pociones = 3

ataque_pesado = 15
ataque_enemigo = 12

turno_gladiador = True

print()
print("=== INICIO DEL COMBATE ===")

while vida_jugador > 0 and vida_enemigo > 0:

    print()
    print(f"{nombre} (HP: {vida_jugador}) vs Enemigo (HP: {vida_enemigo}) | Pociones: {pociones}")

    print()
    print("Elige acción:")
    print("1. Ataque Pesado")
    print("2. Rafaga Veloz")
    print("3. Curar")

    opcion = input("Opción: ")

    while not opcion.isdigit() or int(opcion) < 1 or int(opcion) > 3:
        print("Error: ingrese un número valido.")
        opcion = input("Opcion: ")

    opcion = int(opcion)

    # ATAQUE PESADO
    if opcion == 1:

        if vida_enemigo < 20:
            daño = ataque_pesado * 1.5
            vida_enemigo -= daño

            print(f"Golpe critico! atacaste al enemigo por {daño} puntos de daño!")

        else:
            daño = ataque_pesado
            vida_enemigo -= daño

            print(f"Atacaste al enemigo por {daño} puntos de daño")

    # RÁFAGA VELOZ
    elif opcion == 2:

        print(">> Inicias una rafaga de golpes")

        for i in range(3):

            vida_enemigo -= 5

            print("> Golpe conectado por 5 de daño")

            if vida_enemigo <= 0:
                break

    # CURAR
    elif opcion == 3:

        if pociones > 0:

            vida_jugador += 30
            pociones -= 1

            if vida_jugador > 100:
                vida_jugador = 100

            print("Usaste una poción y recuperaste 30 puntos de vida")

        else:
            print("No quedan pociones")

    # Verificar si el enemigo murió
    if vida_enemigo <= 0:
        break

    # Turno del enemigo
    vida_jugador -= ataque_enemigo

    print(f"El enemigo te ataco por {ataque_enemigo} puntos de daño")

# FIN DEL JUEGO
print()

if vida_jugador > 0:
    print(f"VICTORIA! {nombre} ha ganado la batalla.")
else:
    print("DERROTA, has caido en combate.")