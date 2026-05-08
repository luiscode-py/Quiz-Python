# Projeto Quiz - Base

import time # Importar biblioteca tiem para manipular tempo dentro do script.

score = 0 # Definindo um esquema de pontuação.

print("Bem vindo ao Quiz do Luis! Muito boa sorte")

answer_user = input("Voce quer iniciar o Quiz? S/N : ") # Input para solicitar uma posicão do usuario.

if answer_user != "S":
    print("Processando...")
    time.sleep(3)
    print("Voce escolheu não inicar o Quiz.")
    quit() 


print("Iniciando...")
time.sleep(4)

print("Em que ano foi assinada a lei aurea?" "\n(A)1888\n(B)1890\n(C)1895\n(D)1974\n(E)1914") # \n para pular uma linha sem dar erro de sintaxe.
answer1 = input("Resposta: ")

if answer1 == "A" :
    print("Processando...")
    time.sleep(3)
    print("Certa Respota!")
    score = score + 1
else:
    print("Processando...")
    time.sleep(3)
    print("Respota Incorreta!")

print("Proxima pergunta.\nProcessando...")
time.sleep(3)

print("Quem matou o personagem Itachi no anime Naruto?" "\n(A)Sasuke\n(B)Sakura\n(C)Gara\n(D)RockLee\n(E)Sasori") # \n para pular uma linha sem dar erro de sintaxe.
answer1 = input("Resposta: ")

if answer1 == "A" :
    print("Processando...")
    time.sleep(3)
    print("Certa Respota!\n")
    score = score + 1
else:
    print("Processando...")
    time.sleep(3)
    print("Respota Incorreta!\n")

print(f"Voce chegou ao final do Quiz.\nSua Pontuação foi de: {score}/2")