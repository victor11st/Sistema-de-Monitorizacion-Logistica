import random
import string

LETRAS = string.ascii_letters

def generador_id() -> str:
    """
    Generador de identificadores para los objetos.

    Parámetros:
        None
    
    Returns:
        str: Identificador del objeto.
    """
    numeros = [str(random.randint(0, 9)) for _ in range(7)]
    identificador = ''.join(numeros)
    identificador += ''.join(random.choices(LETRAS, k=2))

    return identificador

    
if __name__ == '__main__':
    print(LETRAS)
    print(generador_id())