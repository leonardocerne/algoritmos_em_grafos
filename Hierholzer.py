def hierholzer(G, inicio):
    adj = [vizinhos[:] for vizinhos in G]
    caminho = []
    pilha = [inicio]
    while pilha:
        u = pilha[-1]
        if adj[u]:
            v = adj[u].pop()
            adj[v].remove(u)
            pilha.append(v)
        else:
            caminho.append(pilha.pop())
    caminho.reverse()
    return caminho


def caminho_hamiltoniano(G):
    n = len(G)
    visitado = [False] * n
    caminho = []

    def backtracking(u):
        caminho.append(u)
        visitado[u] = True
        if len(caminho) == n:
            return True
        for v in G[u]:
            if not visitado[v]:
                if backtracking(v):
                    return True
        caminho.pop()
        visitado[u] = False
        return False
    for inicio in range(n):
        if backtracking(inicio):
            return caminho[:]
    return None