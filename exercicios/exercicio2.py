# Verificando se um grafo é bipartido
def dfs_bipartido(v, adj, cor):
    for w in adj[v]:
        if cor[w] == -1:
            cor[w] = 1 - cor[v]
            if not dfs_bipartido(w, adj, cor):
                return False
        elif cor[w] == cor[v]:
            return False
    return True

adj = [
    [1],        # 0
    [0, 2, 3],  # 1
    [1],        # 2
    [1, 4],     # 3
    [3]         # 4
]

n = len(adj)
cor = [-1]*n
for v in range(n):
    if cor[v] == -1:
        cor[v] = 0
        if not dfs_bipartido(v, adj, cor):
            print(False)
    print(True)

