# Tentar fazer dfs direcionada de cabeça

def dfs(v, adj, t, pe, ps, pai):
    t[0] += 1
    pe[v] = t[0]
    for w in adj[v]:
        if pe[w] == 0:
            pai[w] = v
            dfs(w, adj, t, pe, ps, pai)
        elif ps[w] == 0:
            print("ARESTA DE RETORNO")
        elif pe[v] < pe[w]:
            print("ARESTA DE AVANÇO")
        else:
            print("ARESTA DE CRUZAMENTO")
    t[0] += 1
    ps[v] = t[0]

# Tentar fazer dfs com detecção de CFCs de cabeça

def dfs_cfc(v, adj, t, pe, ps, pai, old, emQ, Q, cfc):
    t[0] += 1
    pe[v] = t[0]
    old[v] = pe[v]
    Q.append(v)
    emQ[v] = True
    for w in adj[v]:
        if pe[w] == 0:
            pai[w] = v
            dfs_cfc(w, adj, t, pe, ps, pai, old, emQ, Q, cfc)
            old[v] = min(old[v], old[w])
        elif ps[w] == 0:
            old[v] = min(old[v], pe[w]) # Aresta de retorno
        else:
            if pe[v] < pe[w]:
                pass # Aresta de avanço
            else: # Aresta de cruzamento
                if emQ[w]:
                    old[v] = min(old[v], pe[w])

    t[0] += 1
    ps[v] = t[0]
    if old[v] == pe[v]: # Raiz da cfc
        comp = []
        while True:
            u = Q.pop()
            emQ[u] = False
            comp.append(u)
            if u == v:
                break
        cfc.append(comp)


# Tentar fazer dfs com ordenacao topologica de cabeça

def dfs_topo(v, adj, pe, ps, t, pai, ordem, emPilha, ciclo):
    t[0] += 1
    pe[v] = t[0]
    emPilha[v] = True
    for w in adj[v]:
        if pe[w] == 0:
            pai[w] = v
            dfs_topo(v, adj, pe, ps, t, pai, ordem, emPilha, ciclo)
        elif emPilha[w]:
            ciclo[0] = True
    t[0] += 1
    ps[v] = t[0]
    emPilha[v] = False
    ordem.insert(0, v)

def ordenacao_topologica(adj):
    n = len(adj)
    pe = [0]*n
    ps = [0]*n
    pai = [-1]*n
    emPilha = [False]*n
    ordem = []
    t = [0]
    ciclo = [False]
    for v in range(n):
        if pe[v] == 0:
            dfs_topo(v, adj, pe, ps, t, pai, ordem, emPilha, ciclo)
    if ciclo[0]:
        return None
    return ordem
    