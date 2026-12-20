# O caixa da cantina precisa de uma calculadora simples no computador para conferir as contas do dia.

n1 = int(input("Digite o 1º valor: "))

op = input("Digite a operação (+, -, * ou /): ")

n2 = int(input("Digite o 2º valor: "))

match op:
    case "+":
        print(f"{n1} + {n2} = {n1+n2}")
    case "-":
        print(f"{n1} - {n2} = {n1-n2}")
    case "*":
        print(f"{n1} X {n2} = {n1*n2}")
    case "/":
        if(n1 == 0 or n2 == 0):
            print("Erro: não é possível dividir por zero!")
        else:
            print(f"{n1} / {n2} = {n1/n2}")
    case _:
            print ("Opção inválido")
    