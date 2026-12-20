class Personagem:
    def __init__(self, nome, classe, dano, defesa, vida):
        self.nome = nome
        self.classe = classe
        self.dano = dano
        self.defesa = defesa
        self.vida = vida

    def ev(self):
        return self.vida > 0

    def hit(self,alvo):
        hit = self.dano - alvo.defesa
        if hit < 1:
            hit = 1


        alvo.vida -= hit

        print(f"{self.nome} atacou {alvo.nome} e causou {hit} de dano!\n"
              f"Vida de {alvo.nome}: {alvo.vida}")
            

        if not alvo.ev():
            print(f"{alvo.nome} foi morto!")


mago = Personagem(nome = "Alvo Dumbledore", classe = "Mago", dano = 80, defesa = 15, vida = 100)
guerreiro = Personagem(nome = "Ragnar Lothbrok", classe = "Guerreiro", dano = 90, defesa = 80, vida = 100)
arqueiro = Personagem(nome = "Robin Hood", classe = "Arqueiro", dano = 75, defesa = 40, vida = 100)

herois = [mago, guerreiro, arqueiro]

print("1 - Alvo Dumbledore (Mago)")
print("2 - Ragnar Lothbrok (Guerreiro)")
print("3 - Robin Hood (Arqueiro)")
escolha = input("Escolha seu personagem: ")

match escolha:
    case "1":
        jogador = mago
        inimigo = guerreiro
    case "2":
        jogador = guerreiro
        inimigo = arqueiro
    case "3":
        jogador = arqueiro
        inimigo = mago
    case _:
        print("Opção inválida!")
        exit()

print(f"Você escolheu o personagem {jogador.nome} - Seu inimigo será {inimigo.nome}\n")

while jogador.ev() and inimigo.ev():
    input("Aperte ENTER para atacar!!!")
    jogador.hit(inimigo)

    if inimigo.ev():
        inimigo.hit(jogador)

if jogador.ev():
    print("\n Você Venceu!!!")
else:
    print("\nVocê Perdeu!!")