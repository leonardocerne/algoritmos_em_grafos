import heapq

INF = float('inf')


def dijkstra(adj, W, r):
    n = len(adj)
    L = [float('inf')]*n
    pai = [-1]*n
    L[r] = 0
    D = [(0, r)]
    while D:
        dist_u, u = heapq.heappop(D)
        if dist_u > L[u]:
            continue
        for v in adj[u]:
            if L[u] + W[(u, v)] < L[v]:
                L[v] = L[u] + W[(u, v)]
                pai[v] = u
                heapq.heappush(D, (L[v], v))
    return L, pai 

def bellman_ford(adj, W, r):
    n = len(adj)
    L = [float('inf')]*n
    pai = [-1]*n
    L[r] = 0
    for _ in range(n - 1):
        for u in range(n):
            for v in adj[u]:
                if L[u] + W[(u, v)] < L[v]:
                    L[v] = L[u] + W[(u, v)]
                    pai[v] = u
    for u in range(n):
        for v in adj[u]:
            if L[u] + W[(u, v)] < L[v]:
                print("Grafo contém ciclo negativo")
    return L, pai

def floyd_warshall(W):
    n = len(W)
    D = [linha[:] for linha in W]
    P = [[None]*n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            if i != j and W[(i, j)] != INF:
                P[i][j] = i
    for k in range(n):
        for i in range(n):
            for j in range(n):
                if D[i][k] + D[k][j] < D[i][j]:
                    D[i][j] = D[i][k] + D[k][j]
                    P[i][j] = P[k][j]
    return D, P