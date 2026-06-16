"""
Problema - Ronda de Inspeção.
Uma equipe de manutenção precisa realizar uma ronda em uma rede de unidades representada
por um dígrafo ponderado G = (V, E), com pesos não negativos. O peso de uma aresta
representa o tempo de deslocamento entre duas unidades.

A equipe começa em uma unidade-base s, deve visitar todos os k pontos obrigatórios indi-
cados e, ao final, deve retornar para s.

A equipe pode passar por vértices intermediários que não são obrigatórios. Além disso, não
é necessário visitar os pontos obrigatórios na ordem em que eles são fornecidos.
Deseja-se minimizar o tempo total da ronda.
Tarefa:
i) calcule o menor custo de uma ronda que começa em s, visita todos os pontos obrigatórios
e retorna para s;
ii) imprima uma ordem ótima de visita dos pontos obrigatórios;
iii) imprima uma rota correspondente no grafo original.
Entrada:
• A primeira linha contém quatro inteiros n, m, k e s;
• cada uma das m linhas seguintes contém três inteiros u, v e w, indicando uma aresta
direcionada de u para v com peso w;

• a última linha contém k inteiros distintos p1, p2, . . . , pk, representando os pontos obri-
gatórios.

Saída:
• Se não existir uma ronda válida, imprima IMPOSSIVEL;
• caso contrário, imprima o custo mínimo da ronda;
• na linha seguinte, imprima uma ordem ótima de visita dos pontos obrigatórios;
• por fim, imprima uma sequência de vértices representando uma rota ótima no grafo
original.

Considere k ≤ 18.
Observação: A rota pode passar por vértices não obrigatórios e também pode passar por
um ponto obrigatório antes do momento em que ele aparece na ordem ótima impressa. A
ordem ótima impressa deve indicar a ordem em que os pontos obrigatórios são escolhidos
pela programação dinâmica.
Algoritmo esperado (em alto nível):
1) Calcular caminhos mínimos entre todos os pares de vértices, por exemplo com Floyd-Warshall.
2) Construir o grafo completo auxiliar sobre os vértices {s, p_1, ..., p_k}, onde o peso entre dois
vértices é a distância mínima no grafo original.
3) Resolver TSP por programação dinâmica em subconjuntos:
dp[M][i] = menor custo para sair de s, visitar os pontos obrigatórios do conjunto M
e terminar no ponto obrigatório p_i.
dp[{i}][i] = dist[s][p_i]
dp[M][i] = min_{j em M, j != i} dp[M \setminus {i}][j] + dist[p_j][p_i]
4) A resposta é:
min_i dp[Todos][i] + dist[p_i][s].
5) Para imprimir a rota no grafo original, usar a matriz de reconstrução de caminhos mínimos
calculada junto com Floyd-Warshall.
"""

INF = float('inf')

def floyd_warshall(W):
    n = len(W)
    D = [linha[:] for linha in W]
    P = [[None] * n for _ in range (n)]
    for i in range(n):
        for j in range(n):
            if i != j and W[i][j] != INF:
                P[i][j] = i
    for k in range(n):
        for i in range(n):
            for j in range(n):
                if D[i][k] + D[k][j] < D[i][j]:
                    D[i][j] = D[i][k] + D[k][j]
                    P[i][j] = P[k][j]
    return D, P

def reconstroi_caminho(P, s, f):
    if s == f:
        return [s]
    if P[s][f] is None:
        return None
    caminho = [f]
    while f != s:
        f = P[s][f]
        caminho.append(f)
    caminho.reverse()
    return caminho

def resolve_ronda(n, W, s, pontos):
    D, P = floyd_warshall(W)

    k = len(pontos)
    tamanho = 1 << k

    dp = [[INF] * k for _ in range(tamanho)]
    pai = [[None] * k for _ in range(tamanho)]

    for i in range(k):
        if D[s][pontos[i]] != INF:
            dp[1 << i][i] = D[s][pontos[i]]

    for mask in range(tamanho):
        for i in range(k):
            if not (mask & (1 << i)):
                continue

            mask_anterior = mask ^ (1 << i)

            if mask_anterior == 0:
                continue

            for j in range(k):
                if mask_anterior & (1 << j):
                    if D[pontos[j]][pontos[i]] == INF:
                        continue

                    custo = dp[mask_anterior][j] + D[pontos[j]][pontos[i]]

                    if custo < dp[mask][i]:
                        dp[mask][i] = custo
                        pai[mask][i] = j

    todos = tamanho - 1
    melhor = INF
    ultimo = None

    for i in range(k):
        if D[pontos[i]][s] == INF:
            continue

        custo = dp[todos][i] + D[pontos[i]][s]

        if custo < melhor:
            melhor = custo
            ultimo = i

    if melhor == INF:
        print("IMPOSSIVEL")
        return

    ordem_indices = []
    mask = todos
    atual = ultimo

    while atual is not None:
        ordem_indices.append(atual)
        anterior = pai[mask][atual]
        mask = mask ^ (1 << atual)
        atual = anterior

    ordem_indices.reverse()

    ordem = []

    for i in ordem_indices:
        ordem.append(pontos[i])

    sequencia = [s] + ordem + [s]

    rota = []

    for i in range(len(sequencia) - 1):
        a = sequencia[i]
        b = sequencia[i + 1]

        trecho = reconstroi_caminho(P, a, b)

        if trecho is None:
            print("IMPOSSIVEL")
            return

        if len(rota) == 0:
            rota.extend(trecho)
        else:
            rota.extend(trecho[1:])

    print(melhor)
    print(*ordem)
    print(*rota)