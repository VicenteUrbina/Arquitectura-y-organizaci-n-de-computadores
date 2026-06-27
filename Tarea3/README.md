# **Readme Laboratorio 3 Arquitectura y organizacion de computadores**

# Integrantes

### Vicente Urbina

    202310582-1

    vurbinaq@usm.cl

### Cristopher Villagra

    202310584-8

    cvillagra@usm.cl

Ambos pertenecemos al paralelo 201 ( Profesor Viktor Tapia)

---

## Entrega

En la tarea se entrega 2 circuitos en el informa de igual forma se explican las diferencia entre estos pero mas que nada la forma de identificar en que estado empezar es diferente por eso 

se entregan 2 cirucuitos en esta tarea espero que no hayan problemas.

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


En el circuito llamado Circuito3Version2 ese circuito funciona a la perfectcion pero antes de realizar otra prueba es recomendable dejar que termine la transcicion de nodos porque si empezamos otro mientras sigue corriendo otra transicion se bueguea y hay que reiniciar la simulacion

En el circuito llamdo Circuito3-Gate-enable tenemos el mismo problema que el de arriba y recordar que tambien se tienen que prender el bit que se encuentra conectado al sub-cirucuito seleccion en caso de querer aparecer en otro nodo en caso contradio de que no prenda ese bit y ingrese una combinacion de estado seguira apareciendo en el nodo A a menos que prenda el bit

---



# Supuestos

El supuesto que ocupamos en esta tarea que la transcicion de F no se sabe que pasa en F a donde vamos ya que no se especifica asi que la deje como transcicion superfa o don´t care
