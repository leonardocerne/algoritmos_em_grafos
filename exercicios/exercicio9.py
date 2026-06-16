#Lembrar DFS direcionada inteira

def dfs_completa(v, adj, pe, ps, t, pai):
    t[0] += 1
    pe[v] = t[0]
    for w in adj[v]:
        if pe[w] == 0:
            pai[w] = v
            dfs_completa(w, adj, pe, ps, t, pai)
        elif ps[w] == 0:
            print("Aresta de retorno")
        else:
            if pe[v] < pe[w]:
                print("Aresta de avanço")
            else:
                print("Aresta de cruzamento")
    t[0] += 1
    ps[v] = t[0]


def dfs_cfc(v, adj, pe, ps, t, pai, old, Q, emQ, cfc):
    t[0] += 1
    pe[v] = t[0]
    old[v] = pe[v]
    Q.append(v)
    emQ[v] = True
    for w in adj[v]:
        if pe[w] == 0:
            pai[w] = v
            dfs_cfc(w, adj, pe, ps, t, pai, old, Q, emQ, cfc)
            old[v] = min(old[v], old[w])
        elif ps[w] == 0:
            old[v] = min(old[v], pe[w])
        else:
            if pe[v] < pe[w]:
                pass
            else:
                if emQ[w]:
                    old[v] = min(old[v], pe[w])
    t[0] += 1
    ps[w] = t[0]
    if old[v] == pe[v]:
        comp = []
        while True:
            u = Q.pop()
            emQ[u] = False
            comp.append(u)
            if u == v:
                break
        cfc.append(comp)

    
def ordenacao_topologica(v, adj, pe, ps, t, pai, ordem, emPilha, ciclo):
    t[0] += 1
    pe[v] = t[0]
    emPilha[v] = True
    for w in adj[v]:
        if pe[w] == 0:
            pai[w] = v
            ordenacao_topologica(w, adj, pe, ps, t, pai,ordem, emPilha, ciclo)
        elif emPilha[w]:
            ciclo = True
    t[0] += 1
    ps[v] = t[0]
    emPilha[v] = False
    ordem.insert(0, v)

def ordenacao(adj):
    n = len(adj)
    pe = [0]*n
    ps = [0]*n
    t = [0]
    pai = [-1]*n
    emPilha = [False]*n
    ciclo = [False]
    ordem = []
    for v in range(n):
        if pe[v] == 0:
            ordenacao_topologica(v, adj, pe, ps, t, pai, ordem, emPilha, ciclo)
    if ciclo:
        return None
    return ordem    

        