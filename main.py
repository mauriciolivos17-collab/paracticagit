print ("hola mundo")
from functions import sumar
from calculos import area_cuadrado,area_triangulo,area_circulos
print("PRACTICA GIT 13/112025")

def menu ():
    while True :
        print("1.sumar dos numeros ")
        print("2.calcular el area de un triangulo")
        print("3.calcular el area de un cuadrado ")
        print("4.clacular el area de circulo ")
        print("0. salir del prgrama ")
        opcion =input("seleccione su opcion ")

        if opcion=="1":
            a=int(input("digite su primer numero: "))
            b=int(input("digite su segundo numero: "))
            resultado= sumar(a,b)
            print(resultado)
        elif opcion =="2":
            base= float(input("digite su base: "))
            altura=float(input("digite su altura: "))
            resultado =area_triangulo(base,altura)
            
            print("su area es:",resultado )
        elif opcion=="3":
            lado= float(input("digite su lado 1: "))
            lado=float(input("digite su lado dos : "))
            resultado =area_cuadrado(lado)
            print(resultado)

        elif opcion =="4":
            radio= float(input("ongrese el radio de su circulo:") )
            resultado=area_circulos(radio)
            print("su area es:", resultado )


        elif opcion=="0":
            print("saliendo del programa...")
            break 
        else:
            ("opcion no valida , intyente de nuevo")


menu()
