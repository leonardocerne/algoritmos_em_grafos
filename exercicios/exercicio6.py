# Retornar blocos de cabeça
def dfs_blocos(v, adj, pe,ps, back, t, pai, pilha):
    t[0] += 1
    pe[v] = t
    back[v] = pe[v]
    for w in adj[v]:
        if pe[w] == 0:
            pai[w] = v
            pilha.append((v, w))
            dfs_blocos(w, adj, pe,ps, back, t, pai, pilha)
            back[v] = min(back[v], back[w])
            if back[w] >= pe[v]:
                bloco = []
                while True:
                    e = pilha.pop()
                    bloco.append(e)
                    if e == (v,w):
                        break
                print(bloco)
        elif ps[w] == 0 and w != pai[v]:
            pilha.append((v, w))
            back[v] = min(back[v], pe[w])
    t[0] += 1
    ps[v] = t[0]
    

            