def merge_sort(lista, clave=lambda x: x, descendente=False):
    """Ordena con merge sort (divide y vencerás). Devuelve una lista nueva. O(n log n)."""
    if len(lista) <= 1:
        return list(lista)
    medio = len(lista) // 2
    izquierda = merge_sort(lista[:medio], clave, descendente)
    derecha = merge_sort(lista[medio:], clave, descendente)
    return mezclar(izquierda, derecha, clave, descendente)


def mezclar(izquierda, derecha, clave, descendente):
    """Mezcla dos listas ya ordenadas en una sola. O(n)."""
    resultado = []
    i = j = 0
    while i < len(izquierda) and j < len(derecha):
        a, b = clave(izquierda[i]), clave(derecha[j])
        tomar_izquierda = a >= b if descendente else a <= b
        if tomar_izquierda:
            resultado.append(izquierda[i])
            i += 1
        else:
            resultado.append(derecha[j])
            j += 1
    resultado.extend(izquierda[i:])
    resultado.extend(derecha[j:])
    return resultado


def busqueda_lineal(lista, objetivo):
    """Recorre uno por uno. Sirve con listas sin ordenar. O(n). Devuelve el índice o -1."""
    for i, elemento in enumerate(lista):
        if elemento == objetivo:
            return i
    return -1


def busqueda_binaria(lista_ordenada, objetivo):
    """Busca en una lista ORDENADA descartando la mitad en cada paso. O(log n). Índice o -1."""
    bajo, alto = 0, len(lista_ordenada) - 1
    while bajo <= alto:
        medio = (bajo + alto) // 2
        if lista_ordenada[medio] == objetivo:
            return medio
        if lista_ordenada[medio] < objetivo:
            bajo = medio + 1
        else:
            alto = medio - 1
    return -1
