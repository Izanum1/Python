# Uma estação meteorológica as temperaturas máximas (em ºC) de uma em Uberlândia:
# temperaturas = [28, 31, 27, 33, 30, 26, 29]

temp = [28, 31, 27, 33, 30, 26, 29]

s = sum(temp)
m = s/len(temp)

print(f"Maior temperatura: {max(temp)}")
print(f"Menor temperatura: {min(temp)}")
print(f"Média da semana: {m:.1f}")
