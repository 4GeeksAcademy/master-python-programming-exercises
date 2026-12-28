# `040` Compute robot distance

## 📝 Instrucciones:

Un robot se mueve en un plano comenzando desde el punto de inicio (0,0). El robot puede moverse hacia ARRIBA (UP), ABAJO (DOWN), IZQUIERDA (LEFT) y DERECHA (RIGHT) con pasos dados por parámetro. La traza del movimiento del robot se muestra como una lista de la siguiente manera:

```py
["UP 5", "DOWN 3", "LEFT 3", "RIGHT 2"]
```

Los números después de la dirección son los pasos. Por favor, escribe una función llamada `compute_robot_distance()` que devuelva la distancia final hasta el punto original después de una secuencia de movimientos. Si la distancia es un número decimal, simplemente devuelve el entero más cercano.

## 📎 Ejemplo de entrada:

```py
compute_robot_distance(["UP 5", "DOWN 3", "LEFT 3", "RIGHT 2"])
```

## 📎 Ejemplo de salida:

```py
2
```
