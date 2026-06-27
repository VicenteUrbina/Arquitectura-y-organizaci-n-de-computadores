#Codigo Realizado por Cristopher Villagra y Vicente Urbina

#Tenemos 3 Funciones, 2 para los cambios de base y una ultima para mostrar el mensaje final el cual se muestra por pantalla y finaliza el progrma

#
#Para lo que sirve esta funcion es teniendo en cuenta un decimal lo queremos pasar a cierta base da lo mismo cual sea y retornamos un string para poder manejar las posciones en operaciones posterioresimport chr

#-----------------------------------------------------------------------------------ASCII--------------------------------------------------------------------------------------
#Lo que realiza la funcion decimalBase es recibe 2 parametros, num es el numero recibido en formato str y el segundo parametro es la base a la cual queremos transformar el numero decimal que recibimos
# y mediante condicionales se determina la base a la cual queremos pasar y se realizan las conversiones y juego de string y bits necesarios para hacer la transformacion de base adecuadamente
#----------------------------------------------------------------------------------DECIMAL------------------------------------------------------------------------
def decimalBase(num, base):
    arr=[]
    validador=True
    valorFinal=""
    valor = int(num)
    #------------------------- CAMBIO DE BASE DECIMAL A BINARIA----------------------
    if base == 2:
        while validador:
            aux=valor//2
            num= valor-2*aux
            arr.append(str(num))
            valor=aux
            if aux==0:
                validador= False
        arr.reverse()
        for a in arr:
            valorFinal+=a
        return valorFinal
        #------------------------- CAMBIO DE BASE DECIMAL A OCTAL----------------------
    elif base ==8:
        while validador:
            aux=valor//8
            num= valor-8*aux
            arr.append(str(num))
            valor=aux
            if aux==0:
                validador= False
        arr.reverse()
        for a in arr:
            valorFinal+=a
        return valorFinal
        #------------------------- CAMBIO DE BASE DECIMAL A HEXADECIMAL----------------------
    elif base == 16:
        while validador:
            aux=valor//16
            num= valor-16*aux
            if num<10:
                arr.append(str(num))
            elif num==10:
                arr.append("A")
            elif num==11:
                arr.append("B")
            elif num==12:
                arr.append("C")
            elif num==13:
                arr.append("D")
            elif num==14:
                arr.append("E")
            elif num==15:
                arr.append("F")
            valor=aux
            if aux==0:
                validador= False
        arr.reverse()
        for a in arr:
            valorFinal+=a
        return valorFinal

#--------------------------------------------------------------------------------BINARIO---------------------------------------------------------------------------------------------
#Lo que realiza la funcion binarioBase es recibe 2 parametros, num es el numero recibido en formato str y el segundo parametro es la base a la cual queremos transformar el numero binario que recibimos
# y mediante condicionales se determina la base a la cual queremos pasar y se realizan las conversiones y juego de string y bits necesarios para hacer la transformacion de base adecuadamente
def binarioBase (num,base):
    diccionarioBinarioAOctal = {"000": "0", "001": "1", "010": "2", "011": "3","100": "4", "101": "5", "110": "6", "111": "7",}
    #-----------------------------------CAMBIO DE BINARIO A OCTAL-----------------------------------
    if base==8:
        num = str(num)
        arrAux=[]
        n=0
        valorFinal=""
        if len(num)%3==0:
            while len(num)>n:
                valorFinal += diccionarioBinarioAOctal[num[n:n+3]]
                n+=3
        elif len(num)%3==1:
            num = "00" + num
            while len(num)>n:
                valorFinal += diccionarioBinarioAOctal[num[n:n+3]]
                n+=3
        elif len(num)%3==2:
            num = "0" + num
            while len(num)>n:
                valorFinal += diccionarioBinarioAOctal[num[n:n+3]]
                n+=3
        n=0
        stop =False
        resultado = ""
        for n in valorFinal:
            if n != "0":
                stop = True
            if stop:
                resultado+=n
        if resultado == "":
            resultado= "0"
        return resultado

    #---------------------------------------CAMBIO DE BINARIO A DECIMAL-------------------------------------
    elif base==10:
        valorFinal=0
        n= len(num)-1
        for caracter in num:
                valorFinal+=2**n *int(caracter)
                n-=1
        return str(valorFinal)
    #----------------------------------------CAMBIO DE BINARIO A HEXADECIMAL--------------------------------------
    elif base==16:
        arrAux=[]
        valorFinal= ""
        verificador = True
        valor=0
        while verificador:
            cantidadStr= len(num)%4
            if cantidadStr ==0:
                verificador = False
                contador = 0
                for a in num:
                    valor+= int(a)*2**(3-contador)
                    contador+=1
                    if contador==4:
                        if valor == 10:
                            valorFinal+="A"
                        elif valor == 11:
                            valorFinal+="B"
                        elif valor == 12:
                            valorFinal+="C"
                        elif valor == 13:
                            valorFinal+="D"
                        elif valor == 14:
                            valorFinal+="E"
                        elif valor == 15:
                            valorFinal+="F"
                        else:
                            valorFinal+=str(valor)
                        contador=0
                        valor=0
            else:
                arrAux=[]
                for a in num:
                    arrAux.append(a)
                arrAux.reverse()
                arrAux.append("0")
                if cantidadStr == 2:
                    arrAux.append("0")
                elif cantidadStr == 1:
                    arrAux.append("0")
                    arrAux.append("0")
                arrAux.reverse()
                num= ""
                for a in arrAux:
                    num+=a
        resultado_limpio = ""
        stop = False
        for caracter in valorFinal:
            if caracter != "0":
                stop = True
            if stop:
                resultado_limpio += caracter
        
        if resultado_limpio == "":
            return "0"
            
        return resultado_limpio


#------------------------------------------------------------------------------------------OCTAL---------------------------------------------------------------------------------------
#Lo que realiza la funcion octalBase es recibe 2 parametros, num es el numero recibido en formato str y el segundo parametro es la base a la cual queremos transformar el numero octal que recibimos
# y mediante condicionales se determina la base a la cual queremos pasar y se realizan las conversiones y juego de string y bits necesarios para hacer la transformacion de base adecuadamente
def octalBase(num,base):
    DiccionarioOctalABinario = {"0": "000", "1": "001", "2": "010", "3": "011","4": "100", "5": "101", "6": "110", "7": "111",}
    valorFinal=""
    #----------------------------------------CAMBIO DE OCTAL A BINARIO--------------------------------------
    if base ==2:
        for bit in num:
            valorFinal+=DiccionarioOctalABinario[bit]
        return valorFinal
    #----------------------------------------CAMBIO DE OCTAL A DECIMAL--------------------------------------
    elif base == 10:
        valorFinal=0
        n= len(num)-1
        for caracter in num:
                valorFinal+=8**n *int(caracter)
                n-=1
        return str(valorFinal)
    #----------------------------------------CAMBIO DE OCTAL A HEXADECIMAL--------------------------------------
    elif base == 16:
        n=0
        diccionariobinarioahexadecimal = {"0000": "0", "0001": "1", "0010": "2", "0011": "3","0100": "4", "0101": "5", "0110": "6", "0111": "7","1000": "8", "1001": "9", "1010": "A", "1011": "B","1100": "C", "1101": "D", "1110": "E", "1111": "F",}
        bitsfinales= ""
        aux=[]
        formabase16=[]
        for pedacito in str(num):
            aux.append(pedacito)
        aux.reverse()
        for pedacito in aux:
            bitsfinales = DiccionarioOctalABinario[pedacito] + bitsfinales #si pegamos con += diccion... el numero cambiaria, primero va el numero nuevo y despues el anterior

        if len(bitsfinales)%4==1:
            bitsfinales = "000"+ bitsfinales
        elif len(bitsfinales)%4==2:
            bitsfinales = "00"+ bitsfinales
        elif len(bitsfinales)%4==3:
            bitsfinales = "0"+ bitsfinales
        while n < len(bitsfinales):
            # para no hacer muchos if, tengo el diccionario
            formabase16.append(diccionariobinarioahexadecimal[bitsfinales[n:n+4]])
            n+=4
        n=0
        stop =False
        for n in formabase16:
            if n != "0":
                stop = True
            if stop:
                valorFinal+=n
        if valorFinal == "":
            valorFinal = "0"
        return valorFinal
        

#----------------------------------------------------------------------------------------HEXADECIMAL------------------------------------------------------------------------------------------
#Lo que realiza la funcion hexadecimalBase es recibe 2 parametros, num es el numero recibido en formato str y el segundo parametro es la base a la cual queremos transformar el numero hexadecimal que recibimos
# y mediante condicionales se determina la base a la cual queremos pasar y se realizan las conversiones y juego de string y bits necesarios para hacer la transformacion de base adecuadamente
def hexadecimalBase(num, base):
    #Posible idea de ocupar un diccionario con las claves para poder optimizar el proceso, lineas de codigo y eficancia dentro del algoritmo ( espero respuesta del ayudante para saber como proceder)
    DiccionarioHexadecimalABinario = {"0": "0000", "1": "0001", "2": "0010", "3": "0011","4": "0100", "5": "0101", "6": "0110", "7": "0111","8": "1000", "9": "1001", "A": "1010", "B": "1011","C": "1100", "D": "1101", "E": "1110", "F": "1111",}
    valorFinal=""
    #----------------------------------------CAMBIO DE HEXADECIMAL A BINARIO--------------------------------------
    if base ==2:
        for bit in num:
            valorFinal+=DiccionarioHexadecimalABinario[bit]
        return valorFinal
    #----------------------------------------CAMBIO DE HEXADECIMAL A OCTAL--------------------------------------        
    elif base == 8:
        DiccionariobinarioaOctal = {"000": "0", "001": "1", "010": "2", "011": "3","100": "4", "101": "5", "110": "6", "111": "7",}
        aux= ""
        for dighex in num:
            aux += DiccionarioHexadecimalABinario[dighex]
        if len(aux)%3==1:
            aux = "00"+aux
        elif len(aux)%3==2:
            aux = "0"+aux
        traspaso =[]
        n=0
        while n < len(aux):
            # para no hacer muchos if, tengo el diccionario
            traspaso.append(DiccionariobinarioaOctal[aux[n:n+3]])
            n+=3
        n=0
        stop =False
        for n in traspaso:
            if n != "0":
                stop = True
            if stop:
                valorFinal+=n
        if valorFinal == "":
            valorFinal = "0"
        return valorFinal
        
    #----------------------------------------CAMBIO DE HEXADECIMAL A DECIMAL--------------------------------------
    elif base == 10:
        n=len(num)-1
        valorFinal=0
        for caracter in num:
            if caracter=="A":
                valorFinal+=(16**n) *10
            elif caracter=="B":
                valorFinal+=(16**n) *11
            elif caracter=="C":
                valorFinal+=(16**n) *12
            elif caracter=="D":
                valorFinal+=(16**n) *13
            elif caracter=="E":
                valorFinal+=(16**n) *14
            elif caracter=="F":
                valorFinal+=(16**n) *15
            elif int(caracter)<10:
                valorFinal+=16**n *int(caracter)
            n-=1
        return str(valorFinal)

#Lo que hace la funcion validadorRango es pasar todos los numeros que esta leyendo una vez detecta nuestro programa que dejamo de analizar numeros y empezamos a analizar ruido lo que hace es toma el numero guardado
# y llama a la funcion validadorRango que ese numero sea la base cuak sea lo pasa a decimal y verifica si se encuentra dentro del rango numerico dicho en el enunciado de la tarea
def validadorRango(num,base):
    if base == 2:
        if  (32<=int(binarioBase(num,10)))and (126 >=int(binarioBase(num,10))):
            return True
        else:
            return False
    elif base == 8:
        if  (32<=int(octalBase(num,10)))and (126 >=int(octalBase(num,10))):
            return True
        else:
            return False
    elif base == 16:
        if  (32<=int(hexadecimalBase(num,10)))and (126 >=int(hexadecimalBase(num,10))):
            return True
        else:
            return False
    else:
        if  (32<=int(num))and (126 >=int(num)):
            return True
        else:
            return False

#Lo que hace convertido sirve como puente entre tanta llamada de funciones y diistintas bases lo que sirve es para siempre llamar a esta y esta  se encarga de ver a que funcion llamar dependiendo de la base en la cual se encuentra el numero y a la cual se quiere convertir
#por eso tambien nos aseguramos que la base en la cual esta y a la que se quiere pasar sean distintas porque si son iguales se deberia dejar asi tal cual el numero ya que no habria que realizar ninguna tipo de conversion.
def convertidor(num,baseActual,basePasar):
    if baseActual == 2:
        if baseActual != basePasar:
            return binarioBase(num,basePasar)
        else:
            return num
    elif baseActual == 8:
        if baseActual != basePasar:
            return octalBase(num,basePasar)
        else:
            return num
    elif baseActual == 10:
        if baseActual != basePasar:
            return decimalBase(num,basePasar)
        else:
            return num
    elif baseActual == 16:
        if baseActual != basePasar:
            return hexadecimalBase(num,basePasar)
        else:
            return num
# La funcion decimaaASCII lo unico que hace es ver si un numero esta dentro del rango nuevamente y ocupamos la funcion chr que no esta dicho en el pdf que esta prohibido ocuparla y realizamaos la transformacion para poder mostrar el mensaje final 
def decimalaASCII(num):
    decimal = int(num)
    if 32<= decimal <=126:
        return chr(decimal)
    return ""



print("------------DECODIFICADOR DE NOTAS------------")
validador = False
# El while lo unico que hace es verificar que la persona ingrese una de las 4 opciones que le damos y en el caso de que no ingrese una de las opcines dadas le damos a escoger denuevo hasta que ingrese una de las opciones dadas
while not validador:
    # No borrar los numeros y caracteres raros de al principipo son para poder ponerle color a los textos de salidad
    valorBase = int(input("\033[32mIngrese la base en la cual desea visualizar los datos \n"
    + "Binaria (Ingrese un 2)\n"
    + "Octagonal (Ingrese un 8)\n"
    + "Decimal (Ingrese un 10)\n"
    + "Hexadecimal (Ingrese un 16)\n"
    +": \033[0m"))
    if (valorBase == 2) or (valorBase == 8) or (valorBase == 10) or (valorBase == 16):
        validador = True
    else:
        print("\n")
        print("\033[31mPorfavor ingrese un numero valido de las opciones dadas :D\033[0m")
        print("\n")
#Aqui uno mismo personaliza el nombre del archivo el cual se va a analizar para poder realizar la conversion de numeros necesaria
nombre_Archivo= "prueba_5.txt"
#validador para saber cuando ir guardando las bases, arregloMenuFinal para ir guardando un arreglo de string que ya contienen todo el mensaje final, diccionarioCaracteres para saber hasta cuantos caracteres de numeros vamos a analizar en el caso de que vayamos a tomar un numero que no se encuentra en el rango de la base lo tomemos como ruido
validador = False
ruido = ""
valorEvaluando=""
diccionarioCaracteres=[]
arregloValorConvertido=[]
arregloValorOriginal=[]
archivo =  open(nombre_Archivo)
mensajeoculto=""
for linea in archivo:
    for caracter in linea:
        if validador and caracter in diccionarioCaracteres:
            valorEvaluando += caracter
            continue
        if validador:
            if valorEvaluando != "":
                if validadorRango(valorEvaluando, base_actual):
                    arregloValorConvertido.append(convertidor(valorEvaluando, base_actual, valorBase))
                    arregloValorOriginal.append(valorEvaluando)
                    # aprovechamos de guardar inmediatamente el mensaje oculto haciendo lo siguiente:
                    mensajeoculto+= decimalaASCII(convertidor(valorEvaluando, base_actual, 10))
                else:
                    ruido += valorEvaluando
            validador = False
            valorEvaluando = ""
        if caracter == "*":
            diccionarioCaracteres = ["0", "1"]
            validador = True
            base_actual = 2
        elif caracter == "&":
            diccionarioCaracteres = ["0", "1", "2", "3", "4", "5", "6", "7"]
            validador = True
            base_actual = 8
        elif caracter == "#":
            diccionarioCaracteres = ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9"]
            validador = True
            base_actual = 10
        elif caracter == "!":
            diccionarioCaracteres = ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9", "A", "B", "C", "D", "E", "F"]
            validador = True
            base_actual = 16
        else:
            ruido += caracter
# al terminar el For si el ultimo caracter no es un espacio, el programa no guarda el ultimo numero, ya que, termina antes, por esto hare lo mismo q dentro del for, en linea 369 a  372
    if valorEvaluando != "":
        if validadorRango(valorEvaluando, base_actual):
            arregloValorConvertido.append(convertidor(valorEvaluando, base_actual, valorBase))
            arregloValorOriginal.append(valorEvaluando)
            mensajeoculto+= decimalaASCII(convertidor(valorEvaluando, base_actual, 10))
        else:
            ruido += valorEvaluando
archivo.close()
print("[+] Procesando archivo: notas_dm.txt...")
print("[!] Filtrando ruido místico (valores fuera de rango ASCII)...")
print(f"LISTA DE VALORES EXTRAÍDOS" + "Base" + str(valorBase) + ":")
print("\n" + "-"*50 + "\n")
n=1
for convertido, original in zip(arregloValorConvertido, arregloValorOriginal):
    print(f"Valor {n}: {convertido} (Original: {original})")
    n+=1
print("\n" + "-"*50 + "\n")
print(f"\n" + "MENSAJE DECODIFICADO: \n")
print(mensajeoculto +"\n")
print("[Proceso finalizado con éxito]")    
with open("notas_dm.txt", "w") as archivo_salida:
    archivo_salida.write(ruido)
