# DevOps Robot Demo

Proyecto sencillo en Python que comprueba si un robot puede moverse con
seguridad según la distancia disponible.

## Requisitos

- Python
- Dependencias indicadas en `requirements.txt` (pytest para ejecutar las pruebas)

## Instalación

Instala las dependencias con:

```bash
python -m pip install -r requirements.txt
```

## Uso

La función `can_move(distance)` del módulo `robot` devuelve `True` si la
distancia es estrictamente superior a `0.5`; en caso contrario, devuelve
`False`. Si la distancia es negativa, lanza una excepción `ValueError`.

```python
from robot import can_move

print(can_move(1.0))  # True
print(can_move(0.5))  # False
```

## Pruebas

Ejecuta la suite de pruebas con:

```bash
python -m pytest
```

Las pruebas cubren una distancia segura, una distancia insuficiente, el límite
de `0.5` y una distancia no válida.

## Preguntas de la práctica

### ¿Qué ocurre exactamente en el valor límite de 0.5 metros?

El valor que devuelve es False.

## ¿Qué evento dispara el pipeline? 

El CI es lanzado al realizar un push o una pull request a la rama main, y se ejecuta de manera automática.

## ¿Qué ocurriría si se modifica el código sin ejecutar las pruebas localmente?

No hay garantia de que los nuevos cambios pasen las pruebas que se lancen en CI, destancando dos casos:
- Se añade nuevo codigo y no se añaden test, entonces y para este punto de la práctica, el CI resultaria en Ok.
- Se modifica el comportamiento de la lógica existente, entonces, es posible que los test no se ejecuten correctamente, resultando en un fail del CI.