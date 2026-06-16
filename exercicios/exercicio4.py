# Retornar blocos do grafo
def dfs_blocos(v, adj, pe, ps, back, pai, t, pilha):
    t[0] += 1
    pe[v] = t[0]
    back[v] = pe[v]
    for w in adj[v]:
        if pe[w] == 0:
            pilha.append((v, w))
            pai[w] = v
            dfs_blocos(w, adj, pe, ps, back, pai, t, pilha)
            back[v] = min(back[v], back[w])
            if back[w] >= pe[v]:
                bloco = []
                while True:
                    e = pilha.pop()
                    bloco.append(e)
                    if e == (v, w):
                        break
                print(bloco)
        elif ps[w] == 0 and w != pai[v]:
            pilha.append((v, w))
            back[v] = min(back[v], pe[w])
    t[0] += 1
    ps[v] = t[0]