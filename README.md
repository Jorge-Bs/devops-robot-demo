# DevOps Robot Demo

Proyecto sencillo en Python, para el aprendizaje de DevOps, que simula la comprobacion de si un robot puede moverse con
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

No hay garantía de que los nuevos cambios pasen las pruebas que se lancen en CI, destacando dos casos:
- Se añade nuevo codigo y no se añaden test, entonces y para este punto de la práctica, el CI resultaría en Ok.
- Se modifica el comportamiento de la lógica existente, entonces, es posible que los test no se ejecuten correctamente, resultando en un fail del CI.

# ¿Por qué una etiqueta de versión no equivale a desplegar en producción?

Una etiqueta de version indica un punto donde se ha añadido contenido nuevo, correcciones a la version anterior o simplemente una marca para organizar el codigo, pero para que esta se despliegue tendrá que pasar por otros controles y procesos de aceptación adicionales.

# ¿Qué aporta ejecutar las pruebas en GitHub Actions en vez de solo localmente?

Aporta la capacidad de ejecutar pruebas en un entorno recién creado, sin posibles dependencias que pudieran darse en la maquina local, y también la ejecución sobre hardware diferente.

# ¿Qué sucede cuando un Pull Request contiene un fallo?

Normalmente si contiene un fallo, se deniega dicha pull request y recibe una retroalimentación.

# ¿Para qué sirve proteger main?

Para evitar que llegue contenido a la rama principal sin tener antes una aprobación.

# ¿En qué se diferencian CI, Continuous Delivery y Continuous Deployment?

- CI: Consiste en integrar los cambios de código en la rama principal y verificarlos de forma automática.
- Continuous Delivery: Amplía CI asegurando que cualquier cambio validado pueda empaquetarse y desplegarse de forma segura y repetible en entornos previos y, cuando se decida y apruebe, pase este a producción.
- Continuous Deployment: todo cambio que supere las pruebas automatizadas se despliega automáticamente en producción, sin aprobación manual previa, es decir, Continuous Delivery sin necesidad de aprobación y despliegue manual.

# ¿Es suficiente superar cuatro pruebas para desplegar software en un robot físico? Justifica tu respuesta.

No, no es suficiente, ya que el software de un robot no se comporta igual en un entorno simulado respecto a uno real.

# ¿Qué controles añadirías antes de autorizar un despliegue real en un robot móvil?

Un conjunto de pruebas en unos entornos controlados, con su tasa de aciertos y fallos, estos entornos serían un conjunto de pruebas en un circuito digital, y la repeticion de las pruebas en un circuito físico.