valida = False

while not valida:
    contrasena = input("Crea una contraseña: ")
    tiene_mayuscula = False
    tiene_minuscula = False
    tiene_numero = False

    for caracter in contrasena:
        if caracter.isupper():
            tiene_mayuscula = True
        elif caracter.islower():
            tiene_minuscula = True
        elif caracter.isdigit():
            tiene_numero = True

    if len(contrasena) < 8:
        print(f"La contraseña '{contrasena}' debe tener al menos 8 caracteres.")
    elif not tiene_mayuscula:
        print("La contraseña debe incluir al menos una letra mayúscula.")
    elif not tiene_minuscula:
        print("La contraseña debe incluir al menos una letra minúscula.")
    elif not tiene_numero:
        print("La contraseña debe incluir al menos un número.")
    else:
        valida = True
        print(f"Contraseña válida registrada: {contrasena}")
