"""
Problema - Rede com Contratos Obrigatórios.
Uma empresa deseja conectar n unidades usando cabos de fibra óptica. As possíveis conexões
são representadas por um grafo não direcionado ponderado G = (V, E).
Cada aresta possui um custo e um tipo:
• tipo 0: aresta opcional;
• tipo 1: aresta obrigatória, pois já existe contrato assinado;
• tipo 2: aresta proibida, pois passa por uma área indisponível.
Deseja-se construir uma árvore geradora de custo mínimo que contenha todas as arestas
obrigatórias e nenhuma aresta proibida.
Tarefa:
i) determine se existe uma árvore geradora válida;
ii) se existir, imprima seu custo mínimo;
iii) imprima as arestas escolhidas.
Entrada:
• A primeira linha contém dois inteiros n e m;
• cada uma das m linhas seguintes contém quatro inteiros u, v, w e tipo.
Saída:
• Se não existir árvore geradora válida, imprima IMPOSSIVEL;
• caso contrário, imprima o custo mínimo e as arestas escolhidas.
Observação: Caso as arestas obrigatórias já formem um ciclo, nenhuma árvore geradora
válida pode existir.
"""

# UNION FIND
def makeset(x, pai, rank):
    pai[x] = x
    rank[x] = 0

def find(x, pai):
    while x != pai[x]:
        x = pai[x]
    return x

def union(x, y, pai, rank):
    rx = find(x, pai)
    ry = find(y, pai)

    if rx == ry:
        return rx
    if rank[rx] > rank[ry]:
        pai[ry] = rx
        return rx
    else:
        pai[rx] = ry
        if rank[rx] == rank[ry]:
            rank[ry] += 1
        return ry

def kruskal(V, E):
    pai = {}
    rank = {}
    n = len(V)
    for u in V:
        makeset(u, pai, rank)
    X = []
    for u, v, w, tipo in E:
        if tipo == 1:
            if find(u, pai) == find(v, pai):
                print("IMPOSSIVEL")
                return None
            else:
                X.append((u, v, w, tipo))
                union(u, v, pai, rank)
    opcionais = []
    for u, v, w, tipo in E:
        if tipo == 0:
            opcionais.append((u, v, w, tipo))
    opcionais = sorted(opcionais, key=lambda e: (e[2], e[0], e[1]))
    for u, v, w, tipo in opcionais:
        if find(u, pai) != find(v, pai):
            X.append((u, v, w, tipo))
            union(u, v, pai, rank)
    if len(X) != n - 1:
        print("IMPOSSIVEL")
        return None
    custo = 0
    for u, v, w, tipo in X:
        custo += w
    print(X, custo)

def kruskal_normal(V, E):
    pai = {}
    rank = {}
    n = len(V)
    for u in V:
        makeset(u, pai, rank)
    E = sorted(E)
    X = []
    for u, v, w in E:
        if find(u, pai) != find(v, pai):
            X.append((u, v, w))
            union(u, v, pai, rank)
    return X
        