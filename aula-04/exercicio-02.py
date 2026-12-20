grafo = {
    'A': [('B'), ('C')],
    'B': [('D')],
    'C': [],
    'D': []
}

def grau (grafo, v):
    return 2

print(grau(grafo, 'A'))