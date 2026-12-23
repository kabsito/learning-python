while True:
    n1 = int(input())
    n2 = int(input())
    op = int(input())
    match op:
        case 1: print(f"La suma de {n1} y  {n2} es ", n1+n2)
        case 2: print(f"La resta de {n1} y  {n2} es ", n1-n2)
        case 3: print(f"La multiplicacion de {n1} y  {n2} es ", n1*n2)
        case 4: 
                if (n2 != 0):
                    print(f"La division de {n1} y  {n2} es ", n1/n2)
                else:
                    print("No se puede dividir entre cero")
        case 0: 
                print("Que pase un buen dia") 
                break
        case _: print("no hay opcion disponible para este número")