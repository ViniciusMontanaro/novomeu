import random

elementos = "ABCDEFGHIJKLMNOPQRSTUVXWYXZ1234567890@#%"

tamanho = int(input("diga o comprimento da sua senha"))

senha = ""

for i in range(tamanho):
    caractere = random.choice(elementos)

    senha = senha + caractere

print(f"a senha e: {senha}")
