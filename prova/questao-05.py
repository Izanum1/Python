# Na aula de lógica, a turma brinca de contar de 1 a 30 em voz alta, mas com
# regras especiais inspiradas no sistema operacional do laboratório.

for i in range(1, 31):
    if(i % 3 == 0 and i % 5 == 0):
        print("Linux Mint")
    elif (i % 3 == 0):
        print("Mint")
    elif (i % 5 == 0):
        print("Linux")
    else:
        print(i) 
