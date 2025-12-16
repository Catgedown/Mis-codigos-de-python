 numer1 = int(input("ingrese el primer numero"))
numer2 = int(input("ingrese el sdgundo numero"))
opcion = 0
while(True):
 opcion = int(input("ingrese el numero de opcion opc>
 if opcion == 1:
  numer3 = numer1 + numer2
   print(numer3)
 if opcion == 2:
  numer3 = numer1 - numer2
  print(numer3)
 if opcion == 3:
  numer3 = numer1 * numer2
  print(numer3)
 if opcion == 4:
  numer3 = numer1 / numer2
  print(numer3)
 if opcion == 5:
  numer1 = int(input("ingrese el nuevo numero 1"))
  print("el nuevo numero 2 es",numer1)
 if opcion == 6:
  numer2 = int(input("ingrese el nuevo numero 2"))
  print("el nuevo numero 2 es",numer2)
 if opcion == 7:
  numer3 = numer1 * numer1 *numer1
  print(numer3)
 if opcion == 8:
  numer4 = int(input("ingrese el numero de arriba a >
  numer5 = int(input("ingrese el numero de arriba a >
  numer6 = int(input("ingrese el numero de abajo a l>
  numer7 = numer6 * numer4
  numerfinal = numer7 / numer5
print("su resultado es",numerfinal)
 if opcion == 9:

  numer8 = int(input("ingrese el segundo numero de l>
  numer9 = int(input("ingrese el numero despues del >
  tipodex = int(input("si la cuenta de x es suma ing>
  if tipodex == 1
   print("su operacion es: x  +",numer8,"=",numer9)
   x = numer8 - numer9
   print(x)
  if tipodex == 2
   print("su operacion es: x  -",numer8,"=",numer9)
   x = numer8 + numer9
   print(x)
  if tipodex == 3
    print("su operacion es: x  :",numer8,"=",numer9)
    x = numer8 * numer9
    print(x)
   if tipodex == 4
    print("su operacion es: x  .",numer8,"=",numer9)
    x = numer8 / numer9
    print(x)
 if opcion == 10
  break