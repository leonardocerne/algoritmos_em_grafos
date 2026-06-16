"""
ALGORITMO DE BERGE
"""
def norm(e):
    return tuple(sorted(e))

def arestas_do_caminho(P):
    A = set()
    for i in range(len(P) - 1):
        A.add(norm((P[i], P[i + 1])))
    return A

def vertices_saturados(M):
    S = set()
    for u, v, in M:
        S.add(u)
        S.add(v)
    return S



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

def busca_caminho_aumentante(G, M):
    M = {norm(e) for e in M}
    saturados = vertices_saturados(M)
    insaturados = set(G) - saturados
    for s in insaturados:
        P = dfs_aumentante(G, M, insaturados, s, s, [s], None)
        if P is not None:
            return P
    return None

def dfs_aumentante(G, M, insaturados, origem, v, caminho, anterior):
    if v in insaturados and v != origem:
        return caminho
    for w in G[v]:
        if w in caminho:
            continue
        e = norm((v, w))
        atual = e in M
        if anterior is None or anterior != atual:
            resp = dfs_aumentante(G, M, insaturados, origem, w, caminho + [w], atual)
            if resp is not None:
                return resp
    return None
