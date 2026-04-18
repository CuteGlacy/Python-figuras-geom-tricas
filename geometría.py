    #Funciones axuiliares
    def multiplicar(num1, num2):
        return num1 *num2
    #Funciones de cálculo geométrico
    def cuadrado():
        lado = int(input("\nIngrese en cm la longitud de los lados del cuadrado: "))
        area = multiplicar(lado, lado)
        perimetro = multiplicar(4, lado)
        
        return 0
   
    def rectangulo():
        base = int(input("\nIngrese en cm la longitud de la base: "))
        altura = int(input("Ingrese en cm la longitud de la altura del rectángulo: "))
        area = multiplicar(base, altura)
        perimetro = multiplicar(2, base + altura)
        
        return 0
   
    def triangulo():
        base = int(input("\nIngrese en cm la longitud de la base del triángulo: "))
        altura = int(input("Ingrese en cm la longitud de la altura del triángulo: "))
        linea1 = int(input("Ingrese en cm la longitud de la linea 1 del triángulo: "))
        linea2 = int(input("Ingrese en cm la longitud de la linea 2 del triángulo: "))
        linea3 = int(input("Ingrese en cm la longitud de la linea 3 del triángulo: "))
        area = multiplicar(base, altura) / 2
        perimetro = linea1 + linea2 + linea3
        return 0
   
    def circulo():
        diametro = int(input("\nIngrese en cm el diámetro del círculo: "))
        radio = diametro / 2
        
        return 0
    
    
   #Función principal
    def menu(numOpt):
        lstFiguras = ["Cuadrado", "Rectángulo", "Triángulo"]
    
        for i in range(len(lstFiguras)):
             print(f"{i + 1}Hallar per+imetro y área de un{lstFiguras(i)}")
        print(f"{len(lstFiguras) + 1} Hallar radio del círculo")
    
        if numOpt == 1:
            cuadrado()
        elif numOpt == 2:
            rectangulo()
        elif numOpt == 3:
            triangulo()
        else:
            circulo()            
    

opcionUsuario = int(input("Selecione una opción (1 al 4): "))

if opcionUsuario > 0 and opcionUsuario <= 4:
    menu(opcionUsuario)
else:
    print("Ingresaste un valor no apto, inténtelo de nuevo.")  