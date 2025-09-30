""" def Suma(a, b):
    return a+b

def Resta(a, b):
    return a-b

def Multiplicación(a, b):
    return a*b

def División(a, b):   
     try:
         return a/b
         
     except ZeroDivisionError:
         
         print('La división por cero es imposible matemáticamente.')
         return('No se pudo ejecutar.')
z = 1
while(z!=0):
    try:  

    opc1 = int (input("Introduce el primer número: "))
    opc2 = int (input("Introduce el segundo número: "))

    except ValueError:
          print('Los valores insertados no son válidos.')
          continue
    finally:
          pass

    operación = input('Introduce la operación: \nSuma\nResta\nMultiplicación\nDivisión: \n')

    if operación == 'Suma':
         print(Suma(opc1, opc2))

    elif operación == 'Resta':
         print(Resta(opc1, opc2))

    elif operación == 'Multiplicación':
         print(Multiplicación(opc1, opc2))

    elif operación == 'División': 
         print(División(opc1, opc2))       
         
    else:
          raise TypeError('No se encuentra la opción.')

 """