"""
ALGORITMO DE KRUSKAL
"""

def makeset(x, pai, rank):
    pai[x] = x
    rank[x] = 0

def find(x, pai):
    while x != pai[x]:
        x = pai[x]
    return x

def union(x, y, pai, rank):
    rx = find(x, pai)
    ry = find(y, pai)

    if rx == ry:
        return rx
    if rank[rx] > rank[ry]:
        pai[ry] = rx
        return rx
    else:
        pai[rx] = ry
        if rank[rx] == rank[ry]:
            rank[ry] += 1
        return ry
    


def kruskal(V, E):
    pai = {}
    rank = {}
    for u in V:
        makeset(u, pai, rank)
    X = []
    E = sorted(E)
    for peso, u, v in E:
        if find(u, pai) != find(v, pai):
            X.append((u, v, peso))
            union(u, v, pai, rank)
    return X


"""
ALGORITMO DE PRIM
"""

import heapq

def prim(G, W, r):
    visitado = {v: False for v in G}
    pai = {v: None for v in G}
    chave = {v:float('inf') for v in G}

    chave[r] = 0
    H = [(0, r)]
    X = []
    while H:
        peso, u = heapq.heappop(H)
        if visitado[u]:
            continue
        visitado[u] = True

        if pai[u] is not None:
            X.append((pai[u], u, peso))
        
        for v in G[u]:
            if not visitado[v] and W[(u, v)] < chave[v]:
                chave[v] = W[(u, v)]
                pai[v] = u
                heapq.heappush(H, (chave[v], v))
    return X


def prim(G, W, r):
    visitado = {v: False for v in G}
    pai = {v:None for v in G}
    chave = {v:float('inf') for v in G}
    chave[r] = 0
    H = [(0, r)]
    X = []
    while H:
        peso, u = heapq.heappop(H)
        if visitado[u]:
            continue
        if pai[u] is not None:
            X.append((pai[u], u, peso))
        for v in G[u]:
            if not visitado[v] and W[(u, v)] < chave[v]:
                chave[v] = W[(u, v)]
                pai[v] = u
                heapq.heappush(H, (chave[v], v))
    return X


def boruvka(V, E):
    pai = {}
    rank = {}
    for u in V:
        makeset(u, pai, rank)
    X = []
    custo = 0
    rodada = 1
    while len(X) < len(V) - 1:
        melhor = {}
        for u, v, w in E:
            cu = find(u, pai)
            cv = find(v, pai)
            if cu == cv:
                continue
            a = min(u, v)
            b = max(u, v)
            chave = (w, a, b)
            aresta = (u, v, w)
            if cu not in melhor or chave < melhor[cu][0]:
                melhor[cu] = (chave, aresta)
            if cv not in melhor or chave < melhor[cv][0]:
                melhor[cv] = (chave, aresta)
        adicionadas = []
        for chave, aresta in melhor.values():
            u, v, w = aresta
            if find(u, pai) != find(v, pai):
                union(u, v, pai, rank)
                X.append((u, v, w))
                custo += w
                adicionadas.append((u, v, w))
        print("Rodada", rodada)
        for u, v, w in adicionadas:
            print(u, v, w)
        rodada += 1
    print("custo", custo)
    return X