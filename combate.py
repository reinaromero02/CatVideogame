from collections import deque
from arboles import construir_arbol_fantasma, decidir
from inventario import usar_objeto, agregar_objeto, mostrar_inventario

VIDA_MAXIMA = 100
VIDA_ENEMIGO = 50
DANO_ENEMIGO = 15
DANO_GARRAS = 10
ARMAS = {"Bomba de Catnip": 40, "Espada de Juguete": 25, "Varita Mágica de Plumas": 15}


def elegir_ataque(inventario, leer_opcion):
    """Muestra las armas que tiene el gato y devuelve (nombre, daño). Las garras siempre existen."""
    armas = [a for a in ARMAS if a in inventario]
    for i, arma in enumerate(armas, start=1):
        print(f"{i}) {arma} (daño {ARMAS[arma]})")
    print(f"{len(armas) + 1}) Garras (daño {DANO_GARRAS})")
    eleccion = leer_opcion("Elige tu ataque: ", 1, len(armas) + 1)
    if eleccion == len(armas) + 1:
        return "Garras", DANO_GARRAS
    arma = armas[eleccion - 1]
    usar_objeto(inventario, arma)
    return arma, ARMAS[arma]


def combate_final(estado, leer_opcion):
    """Combate por turnos contra 4 enemigos. La COLA de turnos alterna Gato/Enemigo y el
    ÁRBOL DE DECISIÓN decide qué hace el enemigo. Devuelve ('victoria'|'derrota', derrotados)."""
    print("\nINICIO DE COMBATE EN EL BOSQUE")
    arbol = construir_arbol_fantasma()
    derrotados = 0
    while derrotados < 4:
        vida_enemigo = VIDA_ENEMIGO
        print(f"\n¡Aparece el enemigo {derrotados + 1}! (vida {vida_enemigo})")
        turnos = deque(["Gato", "Enemigo"])
        while vida_enemigo > 0 and estado["vida"] > 0:
            actual = turnos.popleft()
            turnos.append(actual)
            if actual == "Gato":
                nombre, dano = elegir_ataque(estado["inventario"], leer_opcion)
                vida_enemigo = max(0, vida_enemigo - dano)
                print(f"Atacas con {nombre}: -{dano}. Vida del enemigo: {vida_enemigo}")
            else:
                situacion = {"jugador_cerca": True, "vida": vida_enemigo,
                             "esbirros": 3 - derrotados}
                decision = decidir(arbol, situacion)
                if decision == "Atacar al gato":
                    estado["vida"] = max(0, estado["vida"] - DANO_ENEMIGO)
                    print(f"El enemigo te ataca: -{DANO_ENEMIGO}. Tu vida: {estado['vida']}")
                elif decision == "Huir a la Guarida":
                    vida_enemigo = min(VIDA_ENEMIGO, vida_enemigo + 5)
                    print(f"El enemigo huye y se recupera. Vida del enemigo: {vida_enemigo}")
                else:
                    print(f"El enemigo: {decision}")
        if estado["vida"] <= 0:
            print("\nEl gato cae derrotado... FIN: Derrota")
            return "derrota", derrotados
        derrotados += 1
        print(f"Enemigo {derrotados} derrotado. Total derrotados: {derrotados}")

    print("El enemigo 4 suelta la llave, ¡es tu oportunidad!")
    agregar_objeto(estado["inventario"], "Llave de salida")
    mostrar_inventario(estado["inventario"])
    print("\nEncuentras la salida del bosque encantado. ¡Usa la llave para escapar!")
    usar_objeto(estado["inventario"], "Llave de salida")
    print("¡Venciste al fantasma!")
    return "victoria", derrotados
