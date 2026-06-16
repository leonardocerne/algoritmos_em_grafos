def dfs_ponte(v, adj, pe, back, t, pai, pontes):
    t[0] += 1
    pe[v] = t[0]
    back[v] = pe[v]
    for w in adj[v]:
        if pe[w] == 0:
            pai[w] = v
            dfs_ponte(w, adj, pe, back, t, pai, pontes)
            back[v] = min(back[v], back[w])
            if back[w] > pe[v]:
                pontes.append((v, w))
        elif w != pai[v]:
            back[v] = min(back[v], pe[w])