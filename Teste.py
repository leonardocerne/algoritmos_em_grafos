from collections import deque
def norm(e):
    return tuple(sorted(e))


def arestas_do_caminho(P):
    A = set()
    for i in range(len(P) - 1):
        A.add(norm((P[i], P[i+1])))

def vertices_saturados(M):
    S = set()
    for u, v in M:
        S.add(u)
        S.add(v)
    return S

def dfs_aumentante(G, M, insaturados, origem, v, caminho, anterior):
    if v in insaturados and v != origem:
        return caminho
    for w in G[v]:
        if w in caminho:
            continue
        e = norm((v, w))
        atual = e in M
        if anterior is None or atual != anterior:
            resp = dfs_aumentante(G, M, insaturados, origem, w, caminho + [w], atual)
            if resp is not None:
                return resp
    return None

def busca_caminho_aumentante(G, M):
    M = {norm(e) for e in M}
    saturados = vertices_saturados(M)
    insaturados = set(G) - saturados
    for s in insaturados:
        P = dfs_aumentante(G, M, insaturados, s, s, [s], None)
        if P is not None:
            return P
    return None

def emparelhamento_maximo(G, M=None):
    if M is None:
        M = set()
    else:
        M = {norm(e) for e in M}
    while True:
        P = busca_caminho_aumentante(G, M)
        if P is None:
            return M
        M = M.symmetric_difference(arestas_do_caminho(P))


def monta_residual(G):
    n = len(G)
    res = [[0]*n for _ in range(n)]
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
        
        