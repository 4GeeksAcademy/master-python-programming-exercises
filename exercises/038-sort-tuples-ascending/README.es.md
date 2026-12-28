# `038` Sort Tuples Ascending

## 📝 Instrucciones:

Escribe una función llamada `sort_tuples_ascending()` que reciba una lista de strings con el formato `name,age,score`, convierta cada uno en una tupla y devuelva la lista de tuplas en orden ascendente, donde `name`, `age` y `score` son strings. El criterio de orden es:

1. Ordenar según el nombre.
2. Luego, ordenar según la edad.
3. Después, ordenar por puntuación.

La prioridad es `name` > `age` > `score`.

## 📎 Ejemplo de entrada:

```py
sort_tuples_ascending(['Tom,19,80', 'John,20,90', 'Jony,17,91', 'Jony,17,93', 'Jason,21,85'])
```

## 📎 Ejemplo de salida:

```py
[('Jason', '21', '85'), ('John', '20', '90'), ('Jony', '17', '91'), ('Jony', '17', '93'), ('Tom', '19', '80')]
```

## 💡 Pistas:

+ Puedes usar `itemgetter` para ordenar por varias claves, o recordar que Python compara las tuplas elemento a elemento.

+ Observa que la salida es una lista con tuplas en su interior.
