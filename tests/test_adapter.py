"""
Test para el patrón de diseño Strategy
"""

import os
import sys
import pytest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.adapter import AdaptadorCoordenadas

def test_imprimir_gms():
    """Test para verificar el formato de impresión de coordenadas GMS."""
    # Paso 1: Preparación
    adaptador = AdaptadorCoordenadas()

    # Paso 2: Coordenadas GMS de ejemplo
    gms = (40, 44, 30, 'N')  # 40° 44' 30" N
    
    resultado = adaptador.imprimir_gms("Latitud", gms)
    
    # Paso 3: Verificar que el formato es el esperado
    assert resultado == "Latitud: 40° 44′ 30″ N"


def test_gms_a_decimal():
    """Test para convertir coordenadas GMS a decimal."""
    # Paso 1: Preparación
    adaptador = AdaptadorCoordenadas()

    # Paso 2: Caso de prueba para latitud y longitud en GMS
    lat_gms = (40, 44, 30, 'N')  # 40° 44' 30" N
    lon_gms = (3, 42, 15, 'W')  # 3° 42' 15" W
    
    lat_decimal = adaptador.gms_a_decimal(*lat_gms)
    lon_decimal = adaptador.gms_a_decimal(*lon_gms)
    
    # Paso 3: Verificar que la conversión a decimal es correcta
    assert abs(lat_decimal - 40.74166666666667) < 1e-2
    assert abs(lon_decimal - -3.7041666666666663) < 1e-2



if __name__ == '__main__':
    test_imprimir_gms()
    test_gms_a_decimal()