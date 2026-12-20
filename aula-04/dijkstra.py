import heapq


def dijkstra(grafo, origem):
    """Retorna as menores distâncias de `origem` para cada vértice do grafo.

    O grafo é um dicionário {vértice: [(vizinho, peso), ...]}.
    """
    dist = {v: float("inf") for v in grafo}
    dist[origem] = 0
    fila = [(0, origem)]

    while fila:
        d, u = heapq.heappop(fila)
        if d > dist[u]:
            continue
        for vizinho, peso in grafo[u]:
            nova_dist = d + peso
            if nova_dist < dist[vizinho]:
                dist[vizinho] = nova_dist
                heapq.heappush(fila, (nova_dist, vizinho))

    return dist
