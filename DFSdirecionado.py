"""
Aresta de retorno: ps(w) == 0 (está na pilha) e não é pai de v
Aresta de avanço: ps(w) != 0 (saiu da pilha) e PE(v) < PE(w) encurta um caminho já existente entre v e w
Aresta de cruzamento: ps(w) != (saiu da pilha) e PE(v) < PE(w) conecta partes independentes entre v e w
"""

def dfs_recursivo_simples(v, pe, ps, pai, nout):
    global t 
    t = t + 1
    pe[v] = t
    for w in nout[v]:
        if pe[w] == 0:
            # ARESTA AZUL
            pai[w] = v
            dfs_recursivo_simples(w, pe, ps, pai, nout)
        elif ps[w] == 0:
            # ARESTA DE RETORNO (vermelha)
            pass
        elif pe[v] < pe[w]:
            # ARESTA DE AVANÇO (amarela)
            pass
        else:
            # ARESTA DE CRUZAMENTO (verde)
            pass
    t = t + 1
    ps[v] = t


# Floresta de profundidade t é uma floresta geradora de G, ou sejam componentes conexas são árvores
# Somente as arestas azuis pertencem à flores de profundidade T.
# Propriedades:
    # Toda aresta de retorno fecha um ciclo direcionado
    # Equivalentemente, toda aresta de retorno liga um vértice v a um de seus ancestrais na floresta de profundidade T

def dfs_iterativa(n, marca, n_out):
    na_pilha = [0]*n 
    for a in range(n):
        if marca[a] == 0:
            pilha = [a]
            na_pilha[a] = 1
            while pilha != []:
                v = pilha[-1]
                marca[v] = 1
                if n_out[v] != []:
                    w = n_out[v][0]
                    del n_out[v][0]
                    if marca[w] == 0:
                        pilha.append(w)
                        na_pilha[w] = 1
                    elif na_pilha[w] == 1:
                        ciclo = True
                else:
                    na_pilha[v] = 0
                    pilha.pop()


def dfs_cfc(v, adj, pe, ps, old, pai, t, Q, emQ, cfc):
    t[0] += 1
    pe[v] = t[0]
    old[v] = pe[v]
    Q.append(v)
    emQ[v] = True
    for w in adj[v]:
        if pe[w] == 0:
            pai[w] = v
            dfs_cfc(w, adj, pe, ps, old, pai, t, Q, emQ, cfc)
            old[v] = min(old[v], old[w])
        elif ps[0] == 0:
            old[v] = min(old[v], pe[w])
        else:
            if pe[v] < pe[w]:
                pass # ARESTA DE AVANÇO
            else:
                if emQ[w]:
                    old[v] = min(old[v], old[w]) # ARESTA DE CRUZAMENTO
    t[0] += 1
    ps[v] = t[0]
    if old[v] == pe[v]: #RAIZ DA CFC
        comp = []
        while True:
            u = Q.pop()
            emQ[u] = False
            comp.append(u)
            if u == v:
                break
        cfc.append(comp)
    
        
def ordenacao_topologica_sumidouros(adj):
    n = len(adj)
    removido = [False] * n
    ordenacao = []
    for _ in range(n):
        sumidouro = -1
        for v in range(n):
            if removido[v]:
                continue
            grau_saida = 0
            for w in adj[v]:
                if not removido[w]:
                    grau_saida += 1
            if grau_saida == 0:
                sumidouro = v
                break
        if sumidouro == -1:
            return None
        removido[sumidouro] = True
        ordenacao.insert(0, sumidouro)
    return ordenacao



def dfs_topo(v, adj, pe, ps, pai, t, emPilha, ordem, ciclo):
    t[0] += 1
    pe[v] = t[0]
    emPilha[v] = True
    for w in adj[v]:
        if pe[w] == 0:
            pai[w] = v
            dfs_topo(w, adj, pe, ps, pai, t, emPilha, ordem, ciclo)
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
            dfs_topo(v, adj, pe, ps, pai, t, emPilha, ordem, ciclo)
    if ciclo[0]:
        return None
    return ordem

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
            dfs_topo(v, adj, pe, ps, pai, t, emPilha, ordem, ciclo)
    if ciclo[0]:
        return None
    return ordem