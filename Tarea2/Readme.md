# **Readme Laboratorio 2 Arquitectura y organizacion de computadores**

Integrantes

### Vicente Urbina

    202310582-1

    vurbinaq@usm.cl

### Cristopher Villagra

    202310584-8

    cvillagra@usm.cl

Ambos pertenecemos al paralelo 201 ( Profesor Viktor Tapia)

---



## Especificaciones de los algoritmos y desarrollo realizado

Se realizo la tabla de verdad para cada variable, luego de eso se realizo el algoritmo de los mapas de karnaugh para encontrar la funcion minima asociada a cada variable,

Luego intentamos reducir o simplificar la cantidad de compuertas logicas que ibamos a tener en caso de no simplificar usando la ley logica distributiba


# Leyes Distributivas

Las leyes distributivas en lógica proposicional o álgebra de Boole se definen como:

$$
p \cdot (q + r) = (p \cdot q) + (p \cdot r)
$$

$$
p + (q \cdot r) = (p + q) \cdot (p + r)
$$


Luego de tener todas las funciones minimas y simplificadas para cada salida se procede a llevar estas funciones a compuertas logicas en el programa **Logisim-evolution** recordemos que:


| Algebra de Bool | Logisim evolution |
| --------------- | ----------------- |
| +               | OR                |
| *               | AND               |

Las implementaciones de cada una de las variables se pueden apreciar en la carpeta Informe 4.2\ Imagenes\ Circuito completo

---



# Instrucciones para ejecutar el circuito en Logisim Evolution

**Descarga nuestro archivo `decodificador.circ` y ubícalo en alguna carpeta de tu dispositivo. Luego, ejecuta Logisim-evolution, dirígete a Archivo $\rightarrow$ Abrir y selecciona el archivo en la ubicación donde lo hayas almacenado. Comprueba que el simulador esté encendido y comienza a verificar las distintas combinaciones de números (0-15) en el subcircuito llamado "Main", para que la modificación de las entradas afecte a todos los demás subcircuitos y no solo a uno en específico.**
