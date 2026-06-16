"""
Problema - Expansão Simultânea da Rede.
Considere um grafo não direcionado, conexo e ponderado G = (V, E). Uma empresa deseja
construir uma árvore geradora mínima usando um processo de expansão simultânea.

Inicialmente, cada vértice forma uma componente isolada. Em cada rodada, cada compo-
nente escolhe a aresta de menor peso que sai dela para outra componente. Todas as arestas

escolhidas na rodada são adicionadas, desde que não formem ciclos.
Tarefa:

i) simule o processo descrito até obter uma árvore geradora mínima;
ii) imprima, para cada rodada, as arestas escolhidas;
iii) imprima o custo total da árvore obtida.
Entrada:
• A primeira linha contém dois inteiros n e m;
• cada uma das m linhas seguintes contém três inteiros u, v e w, representando uma aresta
não direcionada de peso w.
Saída:
• Para cada rodada, imprima as arestas adicionadas naquela rodada;
• ao final, imprima o custo total da árvore geradora mínima.

Em caso de empate na escolha da menor aresta de uma componente, escolha a aresta lexico-
graficamente menor.
"""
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
    

def boruvka(V, E):
    pai = {}
    rank = {}
    for u in V:
        makeset(u, pai, rank)
    mst = []
    custo = 0
    rodada = 1
    while len(mst) < len(V) - 1:
        melhor = {}
        for u, v, w in E:
            cu = find(u, pai)
            cv = find(v, pai)
            if cu == cv:
                continue
            a = min(u, v)
            b = max(u, v)
            chave = (w, a, b)
            aresta = (u, v, w)
            if cu not in melhor or chave < melhor[cu][0]:
                melhor[cu] = (chave, aresta)
            if cv not in melhor or chave < melhor[cv][0]:
                melhor[cv] = (chave, aresta)
        adicionadas = []
        for chave, aresta in melhor.values():
            u, v, w = aresta
            if find(u, pai) != find(v, pai):
                union(u, v, pai, rank)
                mst.append((u, v, w))
                custo += w
                adicionadas.append((u, v, w))
        print("Rodada", rodada)
        for u, v, w in adicionadas:
            print(u, v, w)
        rodada += 1
    print("Custo", custo)
    return mst