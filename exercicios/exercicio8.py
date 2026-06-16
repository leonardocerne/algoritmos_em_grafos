from collections import deque
# Mostrar que o seguinte algoritmo:
def algoritmo_base(G, D):
    n = len(G)
    pai = [-1]*n
    v = G[0]
    visitados = [False]*n
    visitados[v] = True
    D.append(v)
    while D:
        v = D.pop()
        for w in G[v]:
            if not visitados[w]:
                pai[w] = v
                visitados[w] = True
                D.append(w)
# é uma DFS se D for pilha, e BFS se D for fila:

# A pilha vai explorar o último vizinho inserido sempre, ou seja vai "se aprofundando" no grafo
# já a fila vai explorar na ordem de chegada, nível por nível

# Tentar BFS com classificação de arestas de cabeça

def bfs_completa(G):
    n = len(G)
    F = deque()
    t = 0
    pai = [None]*n
    nivel = [None]*n
    L = [0]*n
    for v in range(n):
        if L[v] == 0:
            t += 1
            nivel[v] = 0
            F.append(v)
            while F:
                v = F.popleft()
                for w in G[v]:
                    if L[w] == 0:
                        t += 1
                        pai[w] = v
                        nivel[w] = nivel[v] + 1
                        L[w] = t
                        F.append(w)
                        print("Aresta descoberta")
                    elif nivel[w] == nivel[v]:
                        if pai[w] == pai[v]:
                            print("Aresta irmao")
                        else:
                            print("Aresta primo")
                    elif nivel[w] == nivel[v] + 1:
                        print("Aresta tio")
    return L, pai, nivel


def menor_distancia(G, s, f):
    n = len(G)
    nivel = [-1]*n
    L = [0]*n
    t = 1
    F = deque()
    nivel[s] = 0
    L[s] = t
    F.append(s)
    while F:
        v = F.popleft()
        if v == f:
            return nivel[v]
        for w in G[v]:
            if L[w] == 0:
                t += 1
                nivel[w] = nivel[v] + 1
                L[w] = t
                F.append(w)
    return -1


def bipartido(G):
    n = len(G)
    cor = [-1]*n
    for s in range(n):
        if cor[s] == -1:
            F = deque()
            cor[s] = 0
            F.append(s)
            while F:
                v = F.popleft()
                for w in G[v]:
                    if cor[w] == -1:
                        cor[w] = cor[v] - 1
                        F.append(w)
                    elif cor[w] == cor[v]:
                        return False
    return True

def arvore_bfs(G, T, raiz=0):
    n = len(G)
    nivel = [-1]*n
    F = deque()
    nivel[raiz] = 0
    F.append(raiz)
    while(F):
        v = F.popleft()
        for w in T[v]:
            if nivel[w] == -1:
                nivel[w] = nivel[v] + 1
                F.append(w)
    for v in range(n):
        for w in G[v]:
            if abs(nivel[w] - nivel[v]) > 1:
                return False
    return True

