
# Readme Laboratorio 4 Arquitectura y organizacion de computadores

# Integrantes

### Vicente Urbina

    202310582-1

    vurbinaq@usm.cl

### Cristopher Villagra

    202310584-8

    cvillagra@usm.cl

Ambos pertenecemos al paralelo 201 ( Profesor Viktor Tapia)

---

# Entrega

En la tarea entregamos los 2 programas en archivos .asm separados. Cada uno resuelve un desafio distinto usando lógica en ensamblador para que funcione bien en el simulador RARS.

---

# Especificaciones de los algoritmos y desarrollo realizado

Para el Desafío 1, hicimos una función que se llama a sí misma para sacar la secuencia. Como es recursiva, usamos la pila (el sp) guardando los datos necesarios para que el programa no se pierda al volver. Para la parte de multiplicar por 2, usamos la instrucción slli para mover los bits a la izquierda, porque el enunciado pedía no usar una multiplicación normal.

Para el Desafío 2, cargamos una lista con los números de las llaves en la memoria. El código las va revisando una por una con estas reglas:

1. Para la paridad, armamos un ciclo que va moviendo los bits a la derecha para contar cuántos "1" tiene la llave, y al final revisamos si esa suma dio un número impar.
2. Para que no tuviera tres "1" seguidos (el patrón 111), usamos un truco con operaciones lógicas usando and y movimientos de bits para pillarlo de una sola vez sin enredarnos con muchos mas ciclos ciclos.

# Instrucciones para ejecutar el Programa en RARS

Para probar las tareas, hay que abrir el programa RARS, ir a File -> Open y cargar el archivo que se quiera probar. Después se aprieta la tecla F3 para compilar el código.

En el subsistema 1, cuando se corre con F5, te va a pedir en la consola ingresar el valor de k. Después de eso hay que ir poniendo los números de las intensidades que queremos calcular y el programa va a mostrar el resultado final con el formato que pide el PDF.

En el subsistema 2, pusimos los datos de prueba directamente en el bloque .data. Al correr el programa con F5, este va a revisar toda la lista de corrido de forma automática e imprimirá cada código en hexadecimal junto con el mensaje de si fue aceptada o rechazada por paridad o por el patrón.

---

# Supuestos

El supuesto que usamos en este laboratorio es que para el Desafío 2, la cantidad total de llaves a revisar está guardada en una variable en la parte .data (llamada limite_llaves), para que el bucle principal sepa exactamente cuándo detenerse y no seguir de largo en la memoria.
