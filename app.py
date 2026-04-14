print(" ingrese usuario")
usuario=input((""))
print("ingrese contraseña")
contraseña=input((""))
if usuario=="adrian22" and contraseña=="1111AA":
    print("entar")
    edad=int(input("Edad:"))
    if edad<18:
        print("acceso restringido por menor de edad")
    else:
         print("acceso denegado")
else:
    print("acceso permitido a toda las opciones ")


