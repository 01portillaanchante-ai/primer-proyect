import random  # 1. Importamos la librería obligatoriamente

password = "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"
usuario = int(input("Escribe la longitud de la contraseña: "))

new_pass = ""  

for i in range(usuario):
    new_pass += random.choice(password)

print("Tu nueva contraseña es:", new_pass)