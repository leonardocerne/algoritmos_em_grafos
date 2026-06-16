"""
1. Problema - Central de Monitoramento.
Uma empresa deseja instalar uma central de monitoramento em uma das cidades de uma
rede representada por um dígrafo ponderado G = (V, E), sem ciclos negativos.
A central instalada em uma cidade c deve conseguir enviar mensagens para todas as outras
cidades. O tempo necessário para alcançar uma cidade v é dado pela distância mínima de c
até v.

Deseja-se escolher uma cidade c que minimize o maior tempo necessário para alcançar qual-
quer outra cidade.

Tarefa:
i) calcule as distâncias mínimas entre todos os pares de vértices;
ii) determine uma melhor cidade para instalar a central;
iii) imprima o valor do maior tempo a partir dessa cidade;
iv) responda consultas de caminhos mínimos entre pares de cidades.
Entrada:
• A primeira linha contém três inteiros n, m e q;
• cada uma das m linhas seguintes contém três inteiros u, v e w, indicando uma aresta
direcionada de u para v com peso w;
• cada uma das q linhas seguintes contém dois inteiros a e b, representando uma consulta
de caminho mínimo de a até b.
Saída:
• Se nenhuma cidade consegue alcançar todas as outras, imprima DESCONECTADO;

• caso contrário, imprima uma melhor cidade c e o valor do maior tempo a partir dela;
• para cada consulta, imprima a distância mínima e um caminho mínimo correspondente,
ou IMPOSSIVEL se não existir caminho.
Em caso de empate na escolha da central, escolha a cidade de menor rótulo.
"""
INF = float('inf')

def floyd_warshall(W):
    n = len(W)
    D = [linha[:] for linha in W]
    P = [[None]*n for _ in range(n)]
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


def preenche_grafo():
    n, m, q = map(int, input().split())
    W = [[float('inf')]*n for i in range(n)]
    for i in range(n):
        W[i][i] = 0
    for i in range(m):
        u, v, w = map(int, input().split())
        W[u][v] = w
    D, P = floyd_warshall(W)
    menor_tempo = INF
    central = None
    for c in range(n):
        if INF in D[c]:
            continue
        tempo = max(D[c])
        if tempo < menor_tempo:
            menor_tempo = tempo
            central = c
    if central is None:
        print("DESCONECTADO")
    else:
        print(central, menor_tempo)
    for i in range(q):
        a, b = map(int, input().split())
        caminho = reconstroi_caminho(P, a, b)
        if caminho is None:
            print("IMPOSSIVEL")
        else:
            print(caminho, D[a][b])
    