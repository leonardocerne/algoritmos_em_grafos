import heapq

def dijkstra(adj, W, r):
    n = len(adj)
    L = [float('inf')]*n
    L[r] = 0
    pai = [-1]*n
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