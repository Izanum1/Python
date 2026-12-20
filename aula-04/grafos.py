#lista de adjacencia: dicionario
#vertice -> [(vizinho, peso), ...]
grafo = {
    'A': [('B', 4), ('C', 1)],
    'B': [('D', 1)],
    'C': [('B', 2), ('D', 5)],
    'D': [],        #sem saidas
}

for v, peso in grafo['A']:  #vizinhos de A
    print(v, peso)          # B 4 / C 1