#Paso 1: Definir el valor de euro y dolar con respecto al Peso Mexicano
tc_eur_a_mxc = 23.70
tc_usd_a_mxc = 20.75
#Paso 2: Solicitar al usuario el tipo de conversión (Euro A Mex o Dólar a Mex)
t_c = input("Ingrese la moneda origen para la conversión (Eur/usd): ")

#Paso 3: Solicitar al usuario el monto a convertir

monto_a_convertir = float(input("Ingrese el monto a convertir: "))

 #Paso 4: Realizar el calculo de conversión utilizando el tipo de cambio correspondiente

if t_c.upper() == "EUR":
   resultado = monto_a_convertir*tc_eur_a_mxc
   print ("El resultado de la conversión es: ", resultado)
elif t_c.upper() == "USD":
    resultado = monto_a_convertir*tc_usd_a_mxc
    print ("El resultado de la conversión es: ", resultado)
else: 
    print("No esta disponible este tipo de conversión actualmente")