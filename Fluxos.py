from collections import deque


def cria_grafo(n):
    return [[] for _ in range(n)]


def add_aresta(G, u, v, cap):
    G[u].append((v, cap))


def monta_residual(G):
    n = len(G)
    res = [[0] * n for _ in range(n)]
    adj_res = [[] for _ in range(n)]

    for u in range(n):
        for v, cap in G[u]:
            if res[u][v] == 0 and res[v][u] == 0:
                adj_res[u].append(v)
                adj_res[v].append(u)
            res[u][v] += cap

    return res, adj_res


def bfs(res, adj_res, s, t):
    pai = [-1] * len(res)
    pai[s] = s
    fila = deque([s])

    while fila:
        u = fila.popleft()

        for v in adj_res[u]:
            if res[u][v] > 0 and pai[v] == -1:
                pai[v] = u

                if v == t:
                    P = []
                    x = t
                    while x != s:
                        P.append((pai[x], x))
                        x = pai[x]
                    P.reverse()
                    return P

                fila.append(v)

    return None


def edmonds_karp(G, s, t):
    res, adj_res = monta_residual(G)
    valor = 0

    while True:
        P = bfs(res, adj_res, s, t)

        if P is None:
            return valor, res, adj_res

        g = min(res[u][v] for u, v in P)
        valor += g

        for u, v in P:
            res[u][v] -= g
            res[v][u] += g


def fluxos_a_partir_residual(G, res):
    fluxo = []

    for u in range(len(G)):
        for v, cap in G[u]:
            fluxo.append((u, v, res[v][u]))

    return fluxo


def corte_minimo(G, res, adj_res, s):
    visitado = [False] * len(G)
    visitado[s] = True
    fila = deque([s])

    while fila:
        u = fila.popleft()

        for v in adj_res[u]:
            if res[u][v] > 0 and not visitado[v]:
                visitado[v] = True
                fila.append(v)

    S = []
    T = []

    for u in range(len(G)):
        if visitado[u]:
            S.append(u)
        else:
            T.append(u)

    corte = []
    capacidade = 0

    for u in S:
        for v, cap in G[u]:
            if not visitado[v]:
                corte.append((u, v))
                capacidade += cap

    return S, T, corte, capacidade
