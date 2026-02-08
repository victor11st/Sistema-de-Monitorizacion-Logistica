"""
Clase: Camion
Patrón de diseño: Observer
"""
import time
import asyncio
import random
from datetime import datetime  # Para agregar el timestamp
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from src.utils.generador_ids import *
from src.singleton import *
from src.adapter import *


    
# Interfaz del observador (será el sistema)
class Observador:
     def actualizar(self, id_camion, datos):
         pass
    
class SistemaObservador(Observador):
    def __init__(self, sistema):
        self.sistema = sistema

    async def actualizar(self, id_camion, datos):
        """Recibe la notificación del camión y procesa los datos."""
        await self.sistema.recibir_datos(id_camion, datos)


# Interfaz para el publicador / sujeto observado (será el camión)
class Publicador:
    def __init__(self):
        self.observadores = []
    
    def agregar_observador(self, observador):
        """Añade un observador / subscriptor."""
        if observador not in self.observadores:
            self.observadores.append(observador)
            print('\nObservador añadido correctamente.')
        else:
            print('\nEl observador ya está registrado en el sistema.')
    
    def eliminar_observador(self, observador):
        """Elimina un observador."""
        if observador in self.observadores:
            self.observadores.remove(observador)
            print('\nObservador eliminado correctamente.')
        else:
            print('\nEl observador no está registrado en el sistema.')

    async def notificar_observadores(self, id_camion, datos):
        """Notifica a todos los observadores"""
        for s in self.observadores:
            await s.actualizar(id_camion, datos)


class Camion(Publicador):
    def __init__(self, sistema):
        super().__init__()
        self.id = generador_id()
        self.sistema = sistema
        self.temperatura = random.uniform(-1, 10)
        self.lat_gms = (38, 00, 00., 'N') # Supuestamente Murcia, todos empiezan ahí
        self.lon_gms = (1, 50, 00, 'W')
        self.humedad = random.uniform(70.0, 100.0) 
        self.agregar_observador(SistemaObservador(sistema)) # Añadimos el sistema como observador

    async def simular_actualizacion_periodica(self):
        """
        Método para simular el envío de datos cada 5 segundos de forma periódica.
        Para evitar variaciones extremas, hacemos al principio un random.uniform, y en códigos posteriores, en lugar de hacern otro random,
        sumamos o restamos x cantidad, para que haya un equilibrio entre los datos.
        """
        while True:
            # Paso 1: Simulamos la actualización de los datos (puedes usar datos aleatorios o un patrón)
            timestamp = datetime.now()
            self.temperatura += random.uniform(-0.5, 0.5)  
            self.humedad += random.uniform(-1, 1)   

            # Paso 2: Coordenadas GMS (latitud y longitud) del camión
            lat_gms = (self.lat_gms[0] + random.uniform(-0.02, 0.02), 00, 00., 'N')
            lon_gms = (self.lon_gms[0] + random.uniform(-0.02, 0.02), 50, 00., 'W')

            # Paso 3: Notificamos a los subscriptores
            datos = (timestamp, self.temperatura, lon_gms, lat_gms, self.humedad)
            await self.notificar_observadores(self.id, datos)

            # Paso 4: Esperar 5 segundos antes de la siguiente actualización
            await asyncio.sleep(5)
