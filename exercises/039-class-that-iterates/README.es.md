# `039` Class that iterates

## 📝 Instrucciones:

1. Define una clase llamada `DivisibleBySevenIterator` que reciba un número `n` al crearse.

2. Agrega un método llamado `generate_divisible_by_seven()`. Debe ser una *generator function* que itere los números divisibles por 7 entre `0` y `n` (inclusive).

3. Crea una instancia de tu clase e imprime los números con un bucle `for`.

## 📎 Ejemplo de entrada:

```py
for number in DivisibleBySevenIterator(21).generate_divisible_by_seven():
    print(number)
```

## 📎 Ejemplo de salida:

```py
0
7
14
21
```

## 💡 Pistas:

+ Lee sobre *generator functions* y `yield`: https://sentry.io/answers/python-yield-keyword/

+ Debes usar `yield` en tu solución.
