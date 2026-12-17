print("-------------------------")
print("             MI CALCULADORA")
print("--------------------------------------")

while True:
        print("")
        print("¿Que operacion deseas realizar?")
        print("1.sumar")
        print("2.restar")
        print("3.multiplicar")
        print("4.divicion")
        print("5.potencia")
        print("6.radicacion")
        print("7.salir")
        print("---------------------------------")

        opcion=input("Elige una opcion: ")

        if opcion=="1":
           num1 = input("Ingresa el primer numero: ")
           num1 = int(num1)
           num2 = input("Ingresa el segundo numero: ")
           num2 = int(num2)
           print("El resultado de la suma es :",num1+num2)

        elif opcion=="2":
           num1 = input("Ingresa el primer numero: ")
           num1 = int(num1)
           num2 = input("Ingresa el segundo numero: ")
           num2 = int(num2)
           print("El resultado de la resta es:",num1-num2)

        elif opcion =="3":
           num1 = input("Ingresa el primer numero: ")
           num1 = int(num1)
           num2 = input("Ingresa el segundo numero: ")
           num2 = int(num2)
           print("El resultado de la multiplicacion es:",num1*num2)

        elif opcion == "4":
           num1 = input("Ingresa el primer numero: ")
           num1 = int(num1)
           num2 = input("Ingresa el segundo numero: ")
           num2 = int(num2)
           print("El resultado de la divicion es:",num1/num2)

        elif opcion == "5":
           num1 = input("Ingresa el primer numero: ")
           num1 = int(num1)
           num2 = input("Ingresa el segundo numero: ")
           num2 = int(num2)
           print("El resultado de la potencia es:",num1**num2)

        elif opcion == "6":
            num1 = input("Ingresa el primer numero: ")
            num1 = int(num1)
            num2 = input("Ingresa el segundo numero: ")
            num2 = int(num2)
            print("El resultado de la radicacion es:",num1**(1/num2))

        elif opcion == "7":
            print("¡Gracias por usar la calculadora!")
            break

        else:
            print("Opcion incorrecta.Intenta nuevamente.")


        print("----------------------------------------")
        print("-----Hasta pronto---------")
        print("-----------------------------------")
            

