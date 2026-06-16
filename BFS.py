from collections import deque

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
            L[v] = t
            F.append(v)
            while F:
                v = F.popleft()
                for w in G[v]:
                    if L[w] == 0:
                        pai[w] = 0
                        nivel[w] = nivel[v] + 1
                        t += 1
                        L[w] = t
                        F.append(w)
                        print("Aresta Descoberta")
                    elif nivel[w] == nivel[v]:
                        if pai[w] == pai[v]:
                            print("Aresta irmão")
                        else:
                            print("Aresta primo")
                    elif nivel[w] == nivel[v] + 1:
                        print("Aresta tio")
    return L, pai, nivel



def menor_distancia(G, s, f):
    n = len(G)
    L = [0]*n
    nivel = [-1]*n
    t = 1
    F = deque()
    L[s] = t
    nivel[s] = 0
    F.append(s)
    while F:
        v = F.popleft()
        if v == f:
            return nivel[v]
        for w in G[v]:
            if L[w] == 0:
                t += 1
                L[w] = t
                nivel[w] = nivel[v] + 1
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
                        cor[w] = 1 - cor[v]
                        F.append(w)
                    elif cor[w] == cor[v]:
                        return False
    return True


def verifica_arvore_bfs(G, T, raiz=0):
    n = len(G)
    nivel = [-1] *n
    F = deque()
    nivel[raiz] = 0
    F.append(raiz)
    while F:
        v = F.popleft()
        for w in T[v]:
            if nivel[w] == -1:
                nivel[w] = nivel[v] + 1
                F.append(w)
    for v in range(n):
        for w in G[v]:
            if abs(nivel[v] - nivel[w]) > 1:
                return False
    return True


def bfs_digrafo(G, s):
    n = len(G)
    visitado = [False] * n
    nivel = [-1] * n
    pai = [None] * n
    
    F = deque()
    
    visitado[s] = True
    nivel[s] = 0
    F.append(s)
    while F:
        v = F.popleft()
        for w in G(v):
            if nivel[w] == -1:
                pai[w] = v
                nivel[w] = nivel[v] + 1
                visitado[w] = True
                F.append(w)
    return nivel, pai
            