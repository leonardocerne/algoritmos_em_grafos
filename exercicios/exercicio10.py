# Ultima testagem

def dfs(v, adj, pe, ps, pai, t):
    t[0] += 1
    pe[v] = t[0]
    for w in adj[v]:
        if pe[w] == 0:
            pai[w] = v
            dfs(w, adj, pe, ps, pai, t)
        elif ps[w] == 0:
            print("Aresta de retorno")
        elif pe[v] < pe[w]:
            print("Aresta de avanço")
        else:
            print("Aresta de cruzamento")
    t[0] += 1
    ps[v] = t[0]

def dfs_cfc(v, adj, pe, ps, t,old, pai, Q, emQ, cfc):
    t[0] += 1
    pe[v] = t[0]
    old[v] = pe[v]
    Q.append(v)
    emQ[v] = True
    for w in adj[v]:
        if pe[w] == 0:
            pai[w] = v
            dfs_cfc(w, adj, pe, ps, t, old, pai, Q, emQ, cfc)
            old[v] = min(old[v], old[w])
        elif ps[w] == 0:
            old[v] = min(old[v], pe[w])
        else:
            if pe[v] < pe[w]:
                print("Aresta de avanço")
            else:
                if emQ[w]:
                    old[v] = min(old[v], pe[w])
    t[0] += 1
    ps[v] = t[0]
    if old[v] == pe[v]:
        comp = []
        while True:
            u = Q.pop()
            emQ[u] = False
            comp.append(u)
            if u == v:
                break
        cfc.append(comp)


def ordenacao_sumidouro(adj):
    