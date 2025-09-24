resposta = 7
tentativas = 3

while tentativas > 0:
    numero = int(input("Digite um número de 0 a 10: "))
    if numero == resposta:
        print("Meus parabéns! Você acertou o número correto")
        break
    else:
        tentativas -= 1
        print(f"Você errou. Restam {tentativas} tentativas.")
else:
    print("Suas tentativas acabaram. O número correto era 7.")
