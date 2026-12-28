# `023` List and tuple

## 📝 Instrucciones:

1. Crea una función llamada `list_and_tuple()` que, dado un conjunto de `n` números como entrada, transforme cada uno de ellos en un string y devuelva una lista y una tupla con ellos.

2. Imprime la lista primero, y en la siguiente línea la tupla.

## 📎 Ejemplo de entrada:

```py
list_and_tuple(34,67,55,33,12,98)
```

## 📎 Ejemplo de salida:

```py
['34', '67', '55', '33', '12', '98']
('34', '67', '55', '33', '12', '98')
```

## 💡 Pistas:

+ La cantidad de parámetros aceptados por la función no está limitada.

+ Para crear una función que acepta un número ilimitado de argumentos, utiliza el operador `*` y luego cualquier nombre que desees. De esta forma:

```py
def my_function(*args):
```
