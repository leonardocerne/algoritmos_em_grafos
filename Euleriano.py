def graus(G):
    return {v: len(G[v]) for v in G}

def vertices_impares(G):
    d = graus(G)
    impares = []
    for v in G:
        if d[v] % 2 == 1:
            impares.append(v)
    return impares

def vertice_inicial(G):
    impares = vertices_impares(G)
    if len(impares) == 2:
        return impares[0]
    if len(impares == 0):
        for v in G:
            if len(G[v]) > 0:
                return v
        return None
    return None

def trilha_euleriana(arestas):
    G = {}
    id_aresta = 0
    for u, v in arestas:
        if u not in G:
            G[u] = []
        if v not in G:
            G[v] = []
        G[u].append((v, id_aresta))
        G[v].append((u, id_aresta))
        id_aresta = id_aresta + 1
    s = vertice_inicial(G)
    if s is None:
        return None
    usadas = [False] * len(arestas)
    pilha = [s]
    trilha = []
    while pilha:
        v = pilha[-1]
        while G[v]:
            w, id_aresta = G[v][-1]
            if not usadas[id_aresta]:
                break
            G[v].pop()
        if G[v]:
            w, id_aresta = G[v].pop()
            usadas[id_aresta] = True
            pilha.append(w)
        else:
            trilha.append(pilha.pop())
    if len(trilha) != len(arestas) + 1:
        return None
    trilha.reverse()
    return trilha