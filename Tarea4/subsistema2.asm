.data
# areglo de llaves de prueba y su cantidad total (m)
arreglo_llaves:.word 0x0000000B, 0x00000007, 0x0000000F, 0x00000005
limite_llaves:.word 4

#mensajes de salida
msg_aceptada:.string " - LLAVE ACEPTADA PORTAL ABIERTO\n"
msg_falla_r1:.string " -> RECHAZADA (Fallo de Paridad)\n"
msg_falla_r2:.string " -> RECHAZADA (Sobrecarga de Patrón)\n"
.text
.globl main
main:
	# Inicialización de punteros y contadores para recorrer el arreglo
	la s1, arreglo_llaves    
	lw s2, limite_llaves     
	li s3, 0                 

bucle_principal:
	# Control del ciclo: Verificar si ya procesamos todas las llaves
	beq s3, s2, fin_programa 
	lw s0, 0(s1)             
	# Imprimir el valor actual de la llave en formato hexadecimal
	mv a0, s0        
	li a7, 34  
	ecall
	# Inicializar registros para evaluar los bits de la llave actual
	mv t0, s0
	li t1, 0
	li t2, 0
	li t3, 32

bucle_paridad:
	# Regla1: Contamos cuantos bits 1 tiene el numero
	beq t2, t3, verificar_r1
	andi t4, t0, 1
	add t1, t1, t4
	srli t0, t0, 1
	addi t2, t2, 1
	j bucle_paridad

verificar_r1:
	# Aqui verificamos si la cantidad de unos es impar
	andi t5, t1, 1
	beq t5, zero, fallo_regla1
	#Aqui lo que hacemos es verificar si existe el patron 111
	srli t0, s0, 1
	and  t0, s0, t0
	srli t4, s0, 2    
	and  t0, t0, t4   
	bne  t0, zero, fallo_regla2
	# Si cumple es aceptada y se imprime el texto
	la a0, msg_aceptada
	li a7, 4 
	ecall
	j pasar_a_siguiente

fallo_regla1:

	# Imprimir mensaje de error por fallo en la regla 1
	la a0, msg_falla_r1
	li a7, 4  
	ecall
	j pasar_a_siguiente

fallo_regla2:

	# Imprimir mensaje de error por fallo en la regla 2
	la a0, msg_falla_r2
	li a7, 4        
	ecall

pasar_a_siguiente:

	# Avanzar a la siguiente posición de memoria (4 bytes) e incrementar el índice
	addi s1, s1, 4          
	addi s3, s3, 1          
	j bucle_principal       

fin_programa:

	# Finalización correcta del programa
	li a7, 10        
	ecall