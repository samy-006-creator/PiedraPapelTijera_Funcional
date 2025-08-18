
import random
from getpass import getpass  # Para ocultar la entrada del jugador

opciones = ["piedra", "papel", "tijera"]

estadisticas_global = {
    "partidas_jugadas": 0,
    "jugador1_gana": 0,
    "jugador2_gana": 0,
    "empates": 0
}

def mostrar_menu_principal():
    print("\nMenú Principal:")
    print("1. Jugar")
    print("2. Reglas del juego")
    print("3. Salir del juego")

def mostrar_menu_jugar():
    print("\nMenú Opciones para Jugar:")
    print("1. Contra la computadora")
    print("2. Multijugador (2 jugadores)")
    print("3. Ver estadísticas de las partidas")
    print("4. Regresar al menú principal")

def mostrar_reglas():
    print("\nReglas del juego:")
    print("- Piedra gana a Tijera")
    print("- Tijera gana a Papel")
    print("- Papel gana a Piedra")

def pedir_eleccion_jugador(jugador_num=1, ocultar=False):
    while True:
        if ocultar:
            eleccion = getpass(f"Jugador {jugador_num}, ingrese su opción (1-Piedra, 2-Papel, 3-Tijera): ")
        else:
            print(f"Jugador {jugador_num}, ingrese su opción (1-Piedra, 2-Papel, 3-Tijera):")
            eleccion = input()
        if eleccion == "1":
            return "piedra"
        elif eleccion == "2":
            return "papel"
        elif eleccion == "3":
            return "tijera"
        else:
            print("Opción inválida. Intenta de nuevo.")

def determinar_ganador(jugador1, jugador2):
    if jugador1 == jugador2:
        return "Empate"
    elif (jugador1 == "piedra" and jugador2 == "tijera") or \
         (jugador1 == "papel" and jugador2 == "piedra") or \
         (jugador1 == "tijera" and jugador2 == "papel"):
        return "Jugador 1 gana"
    else:
        return "Jugador 2 gana"

def mostrar_estadisticas():
    global estadisticas_global
    if estadisticas_global["partidas_jugadas"] == 0:
        print("No hay estadísticas recientes. Juega algunas partidas primero.")
    else:
        print("\nEstadísticas finales de las partidas:")
        print(f"Jugador 1 ganó: {estadisticas_global['jugador1_gana']} partidas")
        print(f"Jugador 2 ganó: {estadisticas_global['jugador2_gana']} partidas")
        print(f"Empates: {estadisticas_global['empates']}")

def jugar_partida(modo, nombre1, nombre2=None):
    """Ejecuta una partida y retorna el resultado y jugadas de jugadores para resumen"""
    if modo == "computadora":
        jugador1_eleccion = pedir_eleccion_jugador()
        jugador2_eleccion = random.choice(opciones)
        resultado = determinar_ganador(jugador1_eleccion, jugador2_eleccion)
        if resultado == "Jugador 1 gana":
            print(f"¡Gana {nombre1}!\n")
        elif resultado == "Jugador 2 gana":
            print("¡Gana Computadora!\n")
        else:
            print("¡Empate!\n")
    elif modo == "multijugador":
        jugador1_eleccion = pedir_eleccion_jugador(1, ocultar=True)
        jugador2_eleccion = pedir_eleccion_jugador(2, ocultar=True)
        resultado = determinar_ganador(jugador1_eleccion, jugador2_eleccion)
        if resultado == "Jugador 1 gana":
            print(f"¡Gana {nombre1}!\n")
        elif resultado == "Jugador 2 gana":
            print(f"¡Gana {nombre2}!\n")
        else:
            print("¡Empate!\n")
    else:
        print("Modo no válido.")
        return None, None, None

    # Actualizar estadísticas globales
    if resultado == "Jugador 1 gana":
        estadisticas_global["jugador1_gana"] += 1
    elif resultado == "Jugador 2 gana":
        estadisticas_global["jugador2_gana"] += 1
    else:
        estadisticas_global["empates"] += 1
    estadisticas_global["partidas_jugadas"] += 1

    return resultado, jugador1_eleccion, jugador2_eleccion

def resumen_partidas(nombre1, nombre2, partidas_resultados):
    """
    Muestra el resumen de cada partida y un resumen estadístico final
    """
    print("\nResumen de partidas:")
    for i, (res, j1, j2) in enumerate(partidas_resultados, 1):
        if res == "Jugador 1 gana":
            print(f"Partida {i}: {nombre1} ganó - {nombre2} perdió")
        elif res == "Jugador 2 gana":
            print(f"Partida {i}: {nombre2} ganó - {nombre1} perdió")
        else:
            print(f"Partida {i}: Empate")

    print("\nEstadísticas:")
    jug1_ganadas = sum(1 for r, _, _ in partidas_resultados if r == "Jugador 1 gana")
    jug1_perdidas = sum(1 for r, _, _ in partidas_resultados if r == "Jugador 2 gana")
    jug1_empates = sum(1 for r, _, _ in partidas_resultados if r == "Empate")
    jug2_ganadas = sum(1 for r, _, _ in partidas_resultados if r == "Jugador 2 gana")
    jug2_perdidas = sum(1 for r, _, _ in partidas_resultados if r == "Jugador 1 gana")
    jug2_empates = jug1_empates
    print(f"{nombre1}: ganó {jug1_ganadas} partidas, perdió {jug1_perdidas} partidas, empató {jug1_empates} partidas")
    print(f"{nombre2}: ganó {jug2_ganadas} partidas, perdió {jug2_perdidas} partidas, empató {jug2_empates} partidas")

def jugar_conjuntos_partidas(modo, nombre1, nombre2=None):
    partidas_resultados = []  # Para almacenar resultados y jugadas de todas las partidas

    # Preguntar si desea definir número de partidas
    while True:
        definir = input(f"\nModo {modo}.\n¿Desea definir número de partidas a jugar? (sí/no): ").strip().lower()
        if definir in ["sí", "si", "s"]:
            while True:
                num_partidas = input("Ingrese número de partidas: ").strip()
                if num_partidas.isdigit() and int(num_partidas) > 0:
                    num_partidas = int(num_partidas)
                    break
                else:
                    print("Número inválido. Intenta de nuevo.")
            # Jugar las N partidas
            for i in range(1, num_partidas + 1):
                print(f"\nPartida {i}")
                res, j1_jug, j2_jug = jugar_partida(modo, nombre1, nombre2)
                partidas_resultados.append((res, j1_jug, j2_jug))
            break
        elif definir in ["no", "n"]:
            # Jugar indefinidamente hasta que decida salir
            partida_num = 0
            jugando = True
            while jugando:
                partida_num += 1
                print(f"\nPartida {partida_num}")
                res, j1_jug, j2_jug = jugar_partida(modo, nombre1, nombre2)
                partidas_resultados.append((res, j1_jug, j2_jug))
                # Preguntar si quiere seguir jugando
                while True:
                    seguir = input("\n¿Desea jugar otra partida? (sí/no): ").strip().lower()
                    if seguir in ["sí", "si", "s"]:
                        break
                    elif seguir in ["no", "n"]:
                        jugando = False
                        break
                    else:
                        print("Por favor responde sí o no.")
            break
        else:
            print("Por favor ingresa sí o no.")

    # Al final mostrar resumen
    resumen_partidas(nombre1, nombre2, partidas_resultados)

def main():
    while True:
        mostrar_menu_principal()
        opcion = input("Seleccione una opción: ")
        if opcion == "1":
            while True:
                mostrar_menu_jugar()
                modo = input("Seleccione una opción: ")
                if modo == "1":
                    nombre_jugador = input("\nIngrese nombre Jugador: ")
                    jugar_conjuntos_partidas("computadora", nombre_jugador)
                elif modo == "2":
                    nombre1 = input("\nIngrese nombre Jugador 1: ")
                    nombre2 = input("Ingrese nombre Jugador 2: ")
                    jugar_conjuntos_partidas("multijugador", nombre1, nombre2)
                elif modo == "3":
                    mostrar_estadisticas()
                elif modo == "4":
                    break
                else:
                    print("Opción inválida. Intenta de nuevo.")
        elif opcion == "2":
            mostrar_reglas()
        elif opcion == "3":
            print("Gracias por jugar. ¡Hasta pronto!")
            break
        else:
            print("Opción inválida. Intenta de nuevo.")

if __name__ == "__main__":
    main()