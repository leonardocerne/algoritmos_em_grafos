def reconstruct(u, v, P):
    if P[u][v] is None:
        return []

    path = [v]
    while v != u:
        v = P[u][v]
        path.append(v)
    path.reverse()
    return path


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
                D[i][j] = min(D[i][j], D[i][k] + D[k][j])
                P[i][j] = P[k][j]
    return D, P



INF = float('inf')

W = [
    [0,   3,   8, INF, -4],
    [INF, 0, INF,   1,  7],
    [INF, 4,   0, INF, INF],
    [2, INF,  -5,  0, INF],
    [INF, INF, INF, 6,  0]
]

dist, pai = floyd_warshall(W)
print(reconstruct(0, 4, pai))

