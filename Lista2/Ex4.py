"""
Problema - Distribuição de Água.
Uma cidade possui reservatórios, estações intermediárias e bairros consumidores. A rede é
representada por um dígrafo com capacidades nas arestas.
Alguns vértices são reservatórios, cada um com uma quantidade máxima de água disponível.
Alguns vértices são bairros consumidores, cada um com uma demanda mínima de água.
Deseja-se saber se é possível satisfazer todas as demandas.
Tarefa:
i) modele o problema como uma instância de fluxo máximo;
ii) determine se todas as demandas podem ser atendidas;
iii) caso não possam, imprima um conjunto de vértices que explique uma limitação de
capacidade da rede.
Entrada:
• A primeira linha contém quatro inteiros n, m, r e b, representando o número de vértices,
arestas, reservatórios e bairros;
• cada uma das m linhas seguintes contém três inteiros u, v e c, representando uma aresta
direcionada de capacidade c;
• as próximas r linhas contêm dois inteiros x e q, indicando que o reservatório x possui
oferta máxima q;
• as próximas b linhas contêm dois inteiros y e d, indicando que o bairro y possui demanda
d.

Saída:
• Se todas as demandas puderem ser atendidas, imprima POSSIVEL e o valor do fluxo
enviado;
• caso contrário, imprima IMPOSSIVEL, o valor máximo de fluxo obtido e um corte mínimo
correspondente.
"""
from collections import deque

def monta_residual(G):
    n = len(G)
    res = [[0] * n for _ in range(n)]
    adj_res = [[] for _ in range(n)]
    for u in range(n):
        for v, cap in G[u]:
            if res[u][v] == 0 and res[v][u] == 0:
                adj_res[u].append(v)
                adj_res[v].append(u)
            res[u][v] += cap
    return res, adj_res

def bfs(res, adj_res, s, t):
    pai = [-1] * len(res)
    pai[s] = s
    fila = deque([s])
    while fila:
        u = fila.popleft()
        for v in adj_res[u]:
            if res[u][v] > 0 and pai[v] == -1:
                pai[v] = u
                if v == t:
                    P = []
                    x = t
                    while x != s:
                        P.append((pai[x], x))
                        x = pai[x]
                    P.reverse()
                    return P
                fila.append(v)
    return None

def edmonds_karp(G, s, t):
    res, adj_res = monta_residual(G)
    valor = 0
    while True:
        P = bfs(res, adj_res, s, t)
        if P is None:
            return valor, res, adj_res
        g = min(res[u][v] for u, v, in P)
        valor += g 
        for u, v in P:
            res[u][v] -= g
            res[v][u] += g


def corte_minimo(G, res, adj_res, s):
    visitado = [False] * len(G)
    visitado[s] = True
    fila = deque([s])
    while fila:
        u = fila.popleft()
        for v in adj_res[u]:
            if res[u][v] > 0 and not visitado[v]:
                visitado[v] = True
                fila.append(v)
    lado_s = []
    lado_t = []
    for u in range(len(G)):
        if visitado[u]:
            lado_s.append(u)
        else:
            lado_t.append(u)
    corte = []
    capacidade = 0
    for u in lado_s:
        for v, cap in G[u]:
            if not visitado[v]:
                corte.append((u, v))
                capacidade += cap
    return lado_s, lado_t, corte, capacidade

def monta_grafo():
    n, m, r, b = map(int, input().split())
    super_origem = n
    super_destino = n + 1
    G = [[] for _ in range(n + 2)]
    for i in range(m):
        u, v, c = map(int, input().split())
        G[u].append((v, c))
    for i in range(r):
        x, q = map(int, input().split())
        G[super_origem].append((x, q))
    demanda_total = 0
    for i in range(b):
        y, d = map(int, input().split())
        G[y].append((super_destino, d))
        demanda_total += d
    valor, res, adj_res = edmonds_karp(G, super_origem, super_destino)
    if valor == demanda_total:
        print("POSSIVEL", valor)
    else:
        print("IMPOSSIVEL", valor)
    lado_s, lado_t, corte, capacidade = corte_minimo(G, res, adj_res, super_origem)
    print("CORTE")
    print(*lado_s)
    print("ARESTAS")
    for u, v, in corte:
        print(u, v)

monta_grafo()




def bfs_de_cabeca(res, adj_res, s, t):
    pai = [-1] * len(res)
    pai[s] = s
    fila = deque([s])
    while fila:
        u = fila.popleft()
        for v in adj_res[u]:
            if res[u][v] > 0 and pai[v] == -1:
                pai[v] = u
                if v == t:
                    P = []
                    x = t
                    while x != s:
                        P.append((pai[x], x))
                        x = pai[x]
                    P.reverse()
                    return P
                fila.append(v)
    return None

def edmonds_karp_de_cabeca(G, s, t):
    res, adj_res = monta_residual(G)
    valor = 0
    while True:
        P = bfs_de_cabeca(res, adj_res, s, t)
        if P is None:
            return valor, res, adj_res
        g = min(res[u][v] for u, v in P)
        valor += g
        for u, v in P:
            res[u][v] -= g
            res[v][u] += g

def corte_minimo_de_cabeça(G, res, adj_res, s):
    visitado = [False] * len(G)
    visitado[s] = True
    fila = deque([s])
    while fila:
        u = fila.popleft()
        for v in adj_res[u]:
            if res[u][v] > 0 and visitado[v] == False:
                visitado[v] = True
                fila.append(v)
    lado_s = []
    lado_t = []
    for u in range(len(G)):
        if visitado[u]:
            lado_s.append(u)
        else:
            lado_t.append(u)
    corte = []
    valor = 0
    for u in lado_s:
        for v, cap in G[u]:
            if not visitado[v]:
                corte.append((u, v))
                valor += cap
    return lado_s, lado_t, corte, valor
