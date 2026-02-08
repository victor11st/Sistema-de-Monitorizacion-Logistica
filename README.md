# Entregable 2- Víctor y Germán 🚛🥦
---
### Índice
1. [Estructura de directorios](#1-estructura-de-directorios)  
2. [Funcionamiento general](#2-funcionamiento-general)  

---
## 1. Estructura de directorios
```
📂 pcd_entregable2_victor_german/
│── 📂 docs/             # Documentación del proyecto 
│   ├── documentacion.pdf      
│── 📂 src/              # Código Python
│   │── 📂 utils/
│   │   ├── generador_ids.py # Genera IDs para los camiones 
│   ├── singleton.py       
│   ├── procesador_datos.py    
│   ├── observer.py
│   ├── adapter.py
│   ├── strategy.py 
│── 📂 tests/            # Tests unitarios con PyTest 
│   ├── test_adapter.py  
│   ├── test_chain_responsibility.py 
│   ├── test_singleton.py
│   ├── test_observer.py
│   ├── test_strategy.py 
│── 📂 uml/              # Diagramas UML
│   ├── diagrama_clases.png    # Diagrama de clases
│   ├── diagrama_clases.ufx    
│   ├── diagrama_secuencia.png # Diagrama de secuencia
│   ├── diagrama_secuencia.ufx
│   ├── casos_de_uso.png       # Casos de uso
│   ├── casos_de_uso.uxf
│── .gitignore           
│── README.md           

```

---
## 2. Funcionamiento general
- **Programa:** El programa se ejecuta desde `singleton.py` (Sistema Logístico).
- **Tests:** Varios tests pedirán que se use el framework de `pytest-asyncio`, entonces no se ejecutarán correctamente usando pytest, pero si llamas las funciones sí que funcionan.
