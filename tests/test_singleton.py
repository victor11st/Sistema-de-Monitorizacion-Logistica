"""
Test para el patrón de diseño Singleton
"""

import os
import sys
import time
import random
from typing import Any

import pytest 

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from src.utils.generador_ids import generador_id
from src.singleton import *
from src.observer import Camion


def test_singleton():
    """Tenemos que confirmar que el Singleton funciona correctamente y es una instancia única."""
    # Paso 1: Comprobamos que dos variables apuntan al mismo sistema
    sis1 = SistemaLogistico.obtener_instancia()
    sis2 = SistemaLogistico.obtener_instancia()

    assert sis1 is sis2

    # Paso 2: Comprobamos que un camión está en ambas variables
    camion = Camion(sis1)
    sis1.registrar_camion(camion)

    assert camion.id in sis2.camiones


if __name__ == '__main__':
    test_singleton()

