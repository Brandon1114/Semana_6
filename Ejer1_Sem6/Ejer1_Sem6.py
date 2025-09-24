num = int(input("Ingrese un numero mayor a 0: "))

while num<=0:
    num=int(input("Error. Ingrese entero mayor a 0: "))

i = 1

while i<=12:
    print(f"{num} x {i} = {num*i}")
    i+=1
