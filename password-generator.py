"""
Proyecto 4 — Generador de contraseñas seguras
Justo lo que tocaste hoy en la uni, pero ahora lo construyes tú mismo.
El programa debe:

Preguntarle al usuario cuántos caracteres quiere en su contraseña
Preguntarle si quiere incluir mayúsculas, números y símbolos (o todos)
Generar la contraseña usando secrets, no random
Mostrarla en pantalla

"""

import secrets
import string

def ask_yes_no(question):
    while True:
        answer = input(question).strip().lower()

        if answer in ("y", "n"):
            return answer 
    
        print("ERROR: Please enter only 'y' or 'n'")

def password_generator():
    try:
        password_length = int(input("Characters in your pasword?: "))
    except ValueError:
        return "ERROR: Please enter only numbers"

    include_uppercase = ask_yes_no("Include uppercase letters?: (y/n): ")
    include_digits = ask_yes_no("Include digits?: (y/n): ")
    include_symbol = ask_yes_no("Include symbol?: (y/n): ")

    character_pool = string.ascii_lowercase
    garantizados = []

    if include_uppercase == "y":
        garantizados.append(secrets.choice(string.ascii_uppercase)) 
        character_pool += string.ascii_uppercase

    if include_digits == "y":
        garantizados.append(secrets.choice(string.digits))
        character_pool += string.digits

    if include_symbol == "y":
        garantizados.append(secrets.choice("#$%&?@"))
        character_pool += "#$%&?@"

    for _ in range(password_length - len(garantizados)):
        garantizados.append(secrets.choice(character_pool))


    password = "".join(
        secrets.choice(garantizados)
        for _ in range(password_length)
    )

    return f"Generated password: {password} \n"


while True:
    print("=== GENERATOR PASSWORDS ===")
    print("1. Create password")
    print("2. Exit")

    user_option = input("Enter your number: ").strip()

    if user_option == "1":
        print(password_generator())
    elif user_option == "2":
        break
    else:
        print("ERROR: Please enter only numbers")


# def password_generator():
#     try:
#         password_length = int(input("Characters in your pasword?: "))
#     except ValueError:
#         return "ERROR: Please enter only numbers"

#     include_uppercase = input("Include uppercase letters?: (y/n): ").lower() == "y"
#     include_digits = input("Include digits letters?: (y/n): ").lower() == "y"
#     include_symbol = input("Include symbol letters?: (y/n): ").lower() == "y"

#     character_pool = string.ascii_lowercase

#     if include_uppercase:
#         character_pool += string.ascii_uppercase
#     if include_digits:
#         character_pool += string.digits
#     if include_symbol:
#         character_pool += "#$%&?@"

#     password = "".join(
#         secrets.choice(character_pool)
#         for _ in range(password_length)
#     )

#     print("Suggested password: ", password + "\n")


# while True:
#     print("=== GENERATOR PASSWORDS ===")
#     print("1. Create password")
#     print("2. Exit")

#     user_option = input("Enter your number: ").strip()

#     if user_option == "1":
#         password_generator()
#     elif user_option == "2":
#         break
#     else:
#         print("ERROR: Please enter only numbers")