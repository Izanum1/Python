# A secretaria do curso precisa de um programa simples que informe a situação de cada
# aluno a partir de duas notas (de 0 a 10).

n1 = float(input("Digite a 1º nota: "))

n2 = float(input("Digite a 2º nota: "))

m = (n1+n2)/2

if(m >= 6):
    print(f"Aprovado!\nSua média é: {m}\n")
elif(m >= 4):
    print(f"Recuperação!\nSua média é: {m}\n")
else:
    print(f"Reprovado!\nSua média é: {m}\n")
