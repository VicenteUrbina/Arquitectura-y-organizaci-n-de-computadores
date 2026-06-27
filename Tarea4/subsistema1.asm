.data
entrada_k:	.asciz "Ingrese k: "
intensidad_n:	.asciz "Ingrese intensidad n: "
final:		.asciz "Intensidad ("
parentesis:	.asciz ") -> Pulso de estabilizacion: "
salto:		.asciz "\n"

.text
.globl main

main:
	#Aqui se le pide en numero k a ingresar al usuario y verificamos que este dentro del rango pedido
	la a0, entrada_k
	li a7, 4
	ecall
	li a7, 5
	ecall
	mv s2, a0
	li t2, 3
	blt s2, t2, fin
	li t2, 15
	bgt s2, t2, fin
	li s3, 0
	
loop:
	#Aqui es el loop que se repite tantas veces como la persona lo haya ingresado en el k
	beq s3, s2, fin
	la a0, intensidad_n
	li a7, 4
	ecall
	li a7, 5
	ecall
	mv s0, a0
	#Aqui hacemos uso de la funcion recursiva y vamos calculando los valores de los P_n
	mv a0, s0
	jal ra, pell
	mv s1, a0
	#Mostramos por consola el resultado de cada uno de los calculos hecho en el formato pedido en el pdf
	la a0, final
	li a7, 4
	ecall
	mv a0, s0
	li a7, 1
	ecall
	la a0, parentesis
	li a7, 4
	ecall
	mv a0, s1
	li a7, 1
	ecall
	la a0, salto
	li a7, 4
	ecall
	#Aqui lo unico que hacemos es sumarle 1 al registro s3 ya que es como nuestro i dentro de nuestro loop con el que vamos comparando con el numero k
	addi s3, s3, 1
	j loop
	
pell:
	# CASOS BASE: Retornos inmediatos si la intensidad evaluada es 0 o 1
	beq a0, zero, caso_base_cero
	li t0, 1
	beq a0, t0, caso_base_uno
	addi sp, sp, -12
	sw ra, 8(sp)
	sw a0, 4(sp)
	# Aqui realizamos el calculo del P_(n-1)
	addi a0, a0, -1
	jal ra, pell
	sw a0, 0(sp)
	# Aqui realizamos el calculo del P_(n-2)
	lw a0, 4(sp)
	addi a0, a0, -2
	jal ra, pell
	# Aqui realizamos el calculo pedido en el pdf 2*P_(n-1) +P_(n-2)
	lw t0, 0(sp)
	slli t0, t0, 1
	add a0, t0, a0
	lw ra, 8(sp)
	addi sp, sp, 12
	jr ra
	
caso_base_cero:
	#Esto es po si el caso del n =0
	li a0, 0
	jr ra
	
caso_base_uno:
	#Esto es po si el caso del n =1
	li a0, 1
	jr ra
	
fin:
	li a7, 10
	ecall