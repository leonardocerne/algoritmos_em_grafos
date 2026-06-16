from collections import deque
"""
1 - Classificação de arestas

Dado um dígrafo, faça uma DFS e classifique cada aresta como:

árvore
retorno
avanço
cruzamento
"""

def DFS_classificacao_arestas(v, adj, pai, pe, ps, t, arestas):
    t[0] += 1
    pe[v] = t[0]
    for w in adj[v]:
        if pe[w] == 0:
            pai[w] = v
            arestas.append((v, w, "ARVORE"))
            DFS_classificacao_arestas(w, adj, pai, pe, ps, t)
        elif ps[w] == 0:
            arestas.append((v, w, "RETORNO"))
        else:
            if pe[v] < pe[w]:
                arestas.append((v, w, "AVANCO"))
            else:
                arestas.append((v, w, "CRUZAMENTO"))
    t[0] += 1
    ps[v] = t[0]


"""
2. Detectar ciclo em dígrafo

Dado um dígrafo:

diga se existe ciclo
"""

def DFS_ciclo(v, adj, pe, ps, t, ciclo):
    t[0] += 1
    pe[v] = t[0]
    for w in adj[v]:
        if pe[w] == 0:
            DFS_ciclo(w, adj, pe, ps, t, ciclo)
        elif ps[w] == 0:
            ciclo[0] = True
    t[0] += 1
    ps[v] = t[0]


"""
3. Ordenação topológica + verificação

Dado um grafo:

se for DAG → imprima uma ordenação topológica
senão → imprima “IMPOSSIVEL”
"""

def DFS_ordenacao_topologica(v, adj, pe, ps, pai, t, ordem, ciclo):
    t[0] += 1
    pe[v] = t[0]
    for w in adj[v]:
        if pe[w] == 0:
            pai[w] = v
            DFS_ordenacao_topologica(w, adj, pe, ps, pai, t, ordem, ciclo)
        elif ps[w] == 0:
            ciclo[0] = True
    t[0] += 1
    ps[v] = t[0]
    ordem.insert(0, v)

def ordenacao_topologica(adj):
    n = len(adj)
    pai = [-1]*n
    pe = [0]*n
    ps = [0]*n
    t = [0]
    ciclo = [False]
    ordem = []
    for v in range(n):
        if pe[v] == 0:
            DFS_ordenacao_topologica(v, adj, pe, ps, pai, t, ordem, ciclo)
    if ciclo[0]:
        print("IMPOSSIVEL")
        return None
    return ordem


"""
4. Número de caminhos em DAG

Dado um DAG e dois vértices s,t:

conte quantos caminhos existem de s até t
"""

def DFS_ordenacao_topologica2(v, adj, pe, ps, pai, t, ordem):
    t[0] += 1
    pe[v] = t[0]
    for w in adj[v]:
        if pe[w] == 0:
            pai[w] = v
            DFS_ordenacao_topologica2(w, adj, pe, ps, pai, t, ordem)
    t[0] += 1
    ps[v] = t[0]
    ordem.append(v)

def caminhos(adj, s, f):
    n = len(adj)
    pe = [0]*n
    ps = [0]*n
    pai = [-1]*n
    t = [0]
    ordem = []
    dp = [0]*n
    dp[s] = 1
    for v in range(n):
        if pe[v] == 0:
            DFS_ordenacao_topologica2(v, adj, pe, ps, pai, t, ordem)
    ordem.reverse()
    for v in ordem:
        for w in adj[v]:
            dp[w] += dp[v]
    return dp[f]

"""
5. Menor caminho com restrição de paridade

Dado um grafo:

encontre o menor caminho de s até t com número par de arestas
"""

def menor_caminho(adj, s, f):
    n = len(adj)
    dist = [[-1]*2 for _ in range(n)]
    F = deque()
    F.append((s, 0))
    dist[s][0] = 0
    while F:
        v, p = F.popleft()
        for w in adj[v]:
            np = 1 - p
            if dist[w][np] == -1:
                dist[w][np] = dist[v][p] + 1
                F.append((w, np))
    return dist[f][0]


"""
7. Distância até o mais próximo especial

Dado um conjunto S:

calcule a menor distância de cada vértice até qualquer vértice de S
"""

def BFS_menor_caminho_s(adj, S):
    n = len(adj)
    nivel = [-1]*n
    F = deque()
    for v in S:
        F.append(v)
        nivel[v] = 0
    while F:
        v = F.popleft()
        for w in adj[v]:
            if nivel[w] == -1:
                nivel[w] = nivel[v] + 1
                F.append(w)
    return nivel

"""
8. Condensação do grafo

Dado um dígrafo:

encontre as CFCs
construa o grafo condensado
imprima suas arestas
"""

def DFS_cfc(v, adj, pe, ps, pai, t, old, Q, emQ, cfc_num, c):
    t[0] += 1
    pe[v] = t[0]
    Q.append(v)
    old[v] = pe[v]
    emQ[v] = True
    for w in adj[v]:
        if pe[w] == 0:
            pai[w] = v
            DFS_cfc(w, adj, pe, ps, pai, t, old, Q, emQ, cfc_num, c)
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
    ps[v] = t[0]
    if pe[v] == old[v]:
        while True:
            u = Q.pop()
            emQ[u] = False
            cfc_num[u] = c[0]
            if u == v:
                c[0] += 1
                break

def condensado(adj):
    n = len(adj)
    pe = [0]*n
    ps = [0]*n
    t = [0]
    pai = [-1]*n
    old = [0]*n
    cfc_num = [0]*n
    c = [0]
    Q = []
    emQ = [False]*n
    for v in range(n):
        if pe[v] == 0:
            DFS_cfc(v, adj, pe, ps, pai, t, old, Q, emQ, cfc_num, c)
    arestas_cfc = set()
    for v in range(n):
        for w in adj[v]:
            if cfc_num[v] != cfc_num[w]:
                arestas_cfc.add((cfc_num[v], cfc_num[w]))
    return list(arestas_cfc)


"""
9. Caminho entre componentes

Após condensar:

diga se existe caminho de CFC(A) até CFC(B)
"""

def caminho_bfs(adj, s, f):
    visitado = [False]*len(adj)
    F = deque()
    F.append(s)
    visitado[s] = True
    while F:
        v = F.popleft()
        if v == f:
                return True
        for w in adj[v]:
            if not visitado[w]:
                visitado[w] = True
                F.append(w)
    return False

def caminho_cfc(adj, a, b):
    n = len(adj)
    pe = [0]*n
    ps = [0]*n
    t = [0]
    pai = [-1]*n
    old = [0]*n
    cfc_num = [0]*n
    c = [0]
    Q = []
    emQ = [False]*n
    for v in range(n):
        if pe[v] == 0:
            DFS_cfc(v, adj, pe, ps, pai, t, old, Q, emQ, cfc_num, c)
    adj_cfc = [[] for _ in range(c[0])]
    for v in range(n):
        for w in adj[v]:
            if cfc_num[v] != cfc_num[w]:
                adj_cfc[cfc_num[v]].append(cfc_num[w])
    return caminho_bfs(adj_cfc, a, b)


"""
10. Mínimo de vértices para alcançar todos

EXATAMENTE estilo dominó, mas:

só peça a quantidade (não os vértices)
"""

def min_vertices(adj):
    n = len(adj)
    pe = [0]*n
    ps = [0]*n
    t = [0]
    pai = [-1]*n
    old = [0]*n
    cfc_num = [0]*n
    c = [0]
    Q = []
    emQ = [False]*n
    for v in range(n):
        if pe[v] == 0:
            DFS_cfc(v, adj, pe, ps, pai, t, old, Q, emQ, cfc_num, c)
    qts_cfc_fonte = [True]*c[0]
    for v in range(n):
        for w in adj[v]:
            if cfc_num[v] != cfc_num[w]:
                qts_cfc_fonte[cfc_num[w]] = False
    return qts_cfc_fonte.count(True)

"""
11. Grafo fortemente conexo?

Diga se o grafo inteiro é uma única CFC.
"""

def DFS_cfc_comp(v, adj, pe, ps, t, pai, old, Q, emQ, cfc):
    t[0] += 1
    pe[v] = t[0]
    old[v] = pe[v]
    Q.append(v)
    emQ[v] = True
    for w in adj[v]:
        if pe[w] == 0:
            pai[w] = v
            DFS_cfc_comp(w, adj, pe, ps, t, pai, old, Q, emQ, cfc)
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
    ps[v] = t[0]
    if pe[v] == old[v]:
        comp = []
        while True:
            u = Q.pop()
            emQ[u] = False
            comp.append(u)
            if u == v:
                break
        cfc.append(comp)

def inteiro_cfc(adj):
    n = len(adj)
    pe = [0]*n
    ps = [0]*n
    t = [0]
    pai = [-1]*n
    old = [0]*n
    cfc = []
    Q = []
    emQ = [False]*n
    for v in range(n):
        if pe[v] == 0:
            DFS_cfc_comp(v, adj, pe, ps, t, pai, old, Q, emQ, cfc)
    if len(cfc) == 1:
        return True
    return False

"""
12. Pontes (bridges)

Dado um grafo não direcionado:

encontre todas as arestas cuja remoção desconecta o grafo
"""
def DFS_pontes(v, adj, pe, ps, t, pai, back, arestas):
    t[0] += 1
    pe[v] = t[0]
    back[v] = pe[v]
    for w in adj[v]:
        if pe[w] == 0:
            pai[w] = v
            DFS_pontes(w, adj, pe, ps, t, pai, back, arestas)
            back[v] = min(back[v], back[w])
            if back[w] > pe[v]:
                arestas.append((v, w))
        elif w != pai[v] and ps[w] == 0:
            back[v] = min(back[v], pe[w])
    t[0] += 1
    ps[v] = t[0]


"""
13. Pontos de articulação

Dado um grafo:

encontre todos os vértices cuja remoção aumenta o número de componentes
"""

def DFS_articulacoes(v, adj, pe, ps, t, pai, back, art):
    t[0] += 1
    pe[v] = t[0]
    back[v] = pe[v]
    filhos = 0
    for w in adj[v]:
        if pe[w] == 0:
            filhos += 1
            pai[w] = v
            DFS_articulacoes(w, adj, pe, ps, t, pai, back, art)
            back[v] = min(back[v], back[w])
            if pai != -1 and back[w] >= pe[v]:
                art[v] = True
        elif pai[v] != w and ps[w] == 0:
            back[v] = min(back[v], pe[w])
    if filhos >= 2:
        art[v] = True
    t[0] += 1
    ps[v] = t[0]


"""
14. Componentes biconexas

Liste todas as componentes biconexas de arestas.
"""

def DFS_comp_biconexas(v, adj, pe, ps, t, pai, back, blocos, pilha):
    t[0] += 1
    pe[v] = t[0]
    back[v] = pe[v]
    for w in adj[v]:
        if pe[w] == 0:
            pai[w] = v
            pilha.append((v, w))
            DFS_comp_biconexas(w, adj, pe, ps, t, pai, back, blocos, pilha)
            back[v] = min(back[v], back[w])
            if back[w] >= pe[v]:
                comp = []
                while True:
                    u = pilha.pop()
                    comp.append(u)
                    if u == (v, w):
                        break
                blocos.append(comp)
        elif pai[v] != w and ps[w] == 0:
            back[v] = min(back[v], pe[w])
            pilha.append((v, w))
    t[0] += 1
    ps[v] = t[0]


"""
15. Verificar se é bipartido

Se for:

imprima as duas partições

senão:

imprima um ciclo ímpar
"""

def reconstruir_ciclo(u, w, pai):
    caminho_u = []
    caminho_w = []
    x = u
    while x != -1:
        caminho_u.append(x)
        x = pai[x]
    y = w
    while y != -1:
        caminho_w.append(y)
        y = pai[y]

    lca = None
    set_w = set(caminho_w)
    for v in caminho_u:
        if v in set_w:
            lca = v
            break

    ciclo = []
    x = u
    while x != lca:
        ciclo.append(x)
        x = pai[x]
    ciclo.append(lca)

    temp = []
    y = w
    while y != lca:
        temp.append(y)
        y = pai[y]
    temp.reverse()
    ciclo += temp
    return ciclo
    

def BFS_bipartido_ciclo(adj):
    n = len(adj)
    cor = [-1]*n
    pai = [-1]*n
    F = deque()
    for v in range(n):
        if cor[v] == -1:
            cor[v] = 0
            pai[v] = -1
            F.append(v)
            while F:
                u = F.popleft()
                for w in adj[u]:
                    if cor[w] == -1:
                        pai[w] = u
                        cor[w] = 1 - cor[u]
                        F.append(w)
                    else:
                        if cor[w] == cor[u]:
                            return reconstruir_ciclo(u, w, pai)
    return None

"""
16. Número mínimo de cores (grafo simples)

Para grafos bipartidos:

resposta = 2
senão → ≥ 3 (não precisa achar, só detectar)
"""

def BFS_bipartido(adj):
    n = len(adj)
    cor = [-1]*n
    F = deque()
    for v in range(n):
        if cor[v] == -1:
            cor[v] = 0
            F.append(v)
            while F:
                u = F.popleft()
                for w in adj[u]:
                    if cor[w] == -1:
                        cor[w] = 1 - cor[u]
                        F.append(w)
                    else:
                        if cor[u] == cor[w]:
                            return False
    return True
    
def num_min_cor(adj):
    if BFS_bipartido(adj):
        return 2
    return 3
                    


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