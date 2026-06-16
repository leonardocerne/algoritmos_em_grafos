# Calculando articulações
def dfs(v, adj, pai, back, pe, ps, t, art):
    t[0] += 1
    pe[v] = t[0]
    filhos = 0
    back[v] = pe[v]
    for w in adj[v]:
        if pe[w] == 0:
            pai[w] = v
            filhos += 1
            dfs(w, adj, pai, back, pe, ps, t, art)
            back[v] = min(back[v], back[w])
            if pai[v] != -1 and back[w] >= pe[v]:
                art[v] = True
        elif ps[w] == 0 and w != pai[v]:
            back[v] = min(back[v], pe[w])
    
    if pai[v] == -1 and filhos >= 2:
        art[v] = True

    t[0] += 1
    ps[v] = t[0]

        

adj = [
    [1],          # 0
    [0, 2, 3],    # 1
    [1, 3],       # 2
    [1, 2, 4],    # 3
    [3]           # 4
]
n = len(adj)
t = [0]
pe = [0]*n
ps = [0]*n
art = [False] * n
back = [0]*n
pai = [-1]*n


for v in range(n):
    if pe[v] == 0:
        dfs(v, adj, pai, back, pe, ps, t, art)
print(pe, ps, art, back, pai)