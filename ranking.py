import json
from ordenamiento import merge_sort

ARCHIVO = "ranking.json"
MAXIMO = 5


def cargar_ranking():
    """Lee el ranking del archivo. Si no existe o está dañado, devuelve lista vacía."""
    try:
        with open(ARCHIVO, encoding="utf-8") as f:
            datos = json.load(f)
    except (OSError, ValueError):
        return []
    if not isinstance(datos, list):
        return []
    return [d for d in datos
            if isinstance(d, dict) and isinstance(d.get("nombre"), str)
            and isinstance(d.get("puntos"), int)]


def registrar_puntaje(nombre, puntos):
    """Agrega el puntaje, ordena de mayor a menor con merge sort y guarda el top."""
    lista = cargar_ranking()
    lista.append({"nombre": nombre, "puntos": puntos})
    top = merge_sort(lista, clave=lambda r: r["puntos"], descendente=True)[:MAXIMO]
    try:
        with open(ARCHIVO, "w", encoding="utf-8") as f:
            json.dump(top, f, ensure_ascii=False)
    except OSError:
        print("(No se pudo guardar el ranking en disco.)")
    return top


def mostrar_ranking(top):
    print("\n=== RANKING ===")
    if not top:
        print("Todavía no hay partidas registradas.")
        return
    for puesto, r in enumerate(top, start=1):
        print(f"{puesto}. {r['nombre']} - {r['puntos']} pts")
