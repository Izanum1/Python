# A lanchonete do campus quer um totem de autoatendimento. O cliente vê um menu
# numerado e digita a opção desejada.

print ("=-=-=-= MENU =-=-=-=")
print ("1- X-Burguer (R$ 15,00)")
print ("2- Pão de queijo (R$ 5,00)")
print ("3- Suco natural (R$ 8,00)")
print ("4- Café (R$ 4,00)")

s = int(input("Escolha uma opção: "))

match s:
    case 1:
        print ("Você escolheu X-Burguer - R$ 15,00")
    case 2:
        print ("Você escolheu Pão de queijo - R$ 5,00")
    case 3:
        print ("Você escolheu Suco natural - R$ 8,00")
    case 4:
        print ("Você escolheu Café - R$ 4,00")
    case _:
        print ("Opção inválido")

