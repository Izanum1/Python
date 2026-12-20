# A pastelaria da feira vende cada pastel por R$ 7,50. O dono quer imprimir
# uma tabela para colar no balcão mostrando quanto o cliente paga de 1 até 10 pastéis.

p = 7.50
cont = 0

for i in range(1, 11):
    cont = cont + p
    print(f"{i} pastel(is) = R${cont:.2f}")