"""
Clase: Sistema
Patrón de diseño: Singleton
"""
import os
import sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import asyncio

# Chain of Responsibility (R3)
from src.procesador_datos import *
# Adapter (R5)
from src.adapter import *
# Observer (R2)
from src.observer import *
# Strategy (R4)
from src.strategy import *

# Singleton (R1)
class SistemaLogistico:
    _unica_instancia = None

    def __init__(self):
        self.camiones = {}  
        self.historial = {} 
        self.procesador_datos = None  # Cadena de procesamiento (Chain of Responsibility)
        self.adaptador = None  # Adaptador de coordenadas GMS a OLC
        self.umbral_temp = 5.75  

    @classmethod
    def obtener_instancia(cls):
        if not cls._unica_instancia:
            cls._unica_instancia = cls()
        return cls._unica_instancia

    def configurar_componentes(self, procesador, adaptador):
        """Configurar el procesador de datos y el adaptador del sistema."""
        self.procesador_datos = procesador
        self.adaptador = adaptador

    def registrar_camion(self, camion):
        if camion.id not in self.camiones and camion.id not in self.historial:
            self.camiones[camion.id] = camion
            self.historial[camion.id] = {}
            print(f'\nCamión con ID {camion.id} registrado correctamente.')
        else:
            print(f'\nCamión con ID {camion.id} fue previamente registrado.')

    async def recibir_datos(self, id_camion: str, datos: tuple) -> None:
        """Recibe datos de un camión y los procesa."""
        timestamp, t, lo, la, h = datos

        # Paso 1: Adapter para las coordenadas
        olc = self.adaptador.obtener_codigo_olc(la, lo)

        # Paso 2: Almacenamos los datos
        self.historial[id_camion][timestamp] = (t, olc, h)

        # Paso 3: Chain of Responsibility
        await self.procesador_datos.procesar(id_camion, datos, self.historial)

        # Paso 4: Hacemos un print para informar al usuario
        sep = '-'*50
        sep2 = '.'*50
        print('\n' + sep)
        print(f'DATOS RECIBIDOS CAMIÓN {id_camion}')
        print(sep2)
        print(f'Temperatura = {t:.2f}')
        print(f'Humedad = {h:.2f}')
        print(f'Coordenadas = {olc}')
        print(sep)

        return None

    def chain_reponsibility(self):
        """Crea la cadena de procesamiento según  el patrón Chain of Responsibility."""
        estadisticas = Calculadora()
        verificar_temp = VerificadorTemp(self.umbral_temp)
        verificar_variacion = VerificadorVariacion()

        # Cadena
        estadisticas.elegir_siguiente(verificar_temp)
        verificar_temp.elegir_siguiente(verificar_variacion)

        return estadisticas

async def main():
    # Paso 1: Iniciar el sistema y sus componentes
    sistema = SistemaLogistico.obtener_instancia()
    adaptador = AdaptadorCoordenadas()
    procesador = sistema.chain_reponsibility()
    sistema.configurar_componentes(procesador, adaptador)

    # Paso 2: Agregar camiones
    camion1 = Camion(sistema)
    camion2 = Camion(sistema)

    sistema.registrar_camion(camion1)
    sistema.registrar_camion(camion2)

    # Paso 3: Arrancar el programa
    await asyncio.gather(
        camion1.simular_actualizacion_periodica(),
        camion2.simular_actualizacion_periodica()
    )


if __name__ == '__main__':
    asyncio.run(main())