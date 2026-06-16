# Escrever dfs com detecção de articulações de cabeça
def dfs(v, adj, t, pe, ps, pai, art, back):
    t[0] += 1
    pe[v] = t[0]
    back[v] = pe[v]
    filhos = 0
    for w in adj[v]:
        if pe[w] == 0:
            pai[w] = v
            filhos += 1
            dfs(w, adj, t, pe, ps, pai, art, back)
            back[v] = min(back[v], back[w])
            if pai[v] != -1 and back[w] >= pe[v]:
                art[v] = True
        elif ps[w] == 0 and w != pai[v]:
            back[v] = min(back[v], pe[w])
    if pai[v] == -1 and filhos >= 2:
        art[v] = True
    t[0] += 1
    ps[v] = t[0]