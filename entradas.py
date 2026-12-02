def leer_opcion(mensaje, minimo, maximo):
    """Pide un número entre minimo y maximo. Nunca lanza error: repite hasta recibir algo válido."""
    while True:
        try:
            texto = input(mensaje).strip()
        except EOFError:
            print("\nNo hay más entradas. Cerrando el juego.")
            raise SystemExit(0)
        except KeyboardInterrupt:
            print("\nJuego interrumpido. ¡Hasta pronto!")
            raise SystemExit(0)
        try:
            numero = int(texto)
        except ValueError:
            print(f"Opcion no valida. Elige un numero del {minimo} al {maximo}.")
            continue
        if numero < minimo or numero > maximo:
            print(f"Opcion no valida. Elige un numero del {minimo} al {maximo}.")
            continue
        return numero