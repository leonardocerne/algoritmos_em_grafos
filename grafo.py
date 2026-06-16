def cria_grafo(V):
    return [[] for _ in range(V)]


def add_aresta(G, i, f):
    G[i].append(f)
    G[f].append(i)


def cria_grafo_mat(n):
    return [[0] * n for _ in range(n)]


def add_aresta_mat(mat, i, f):
    mat[i][f] = 1
    mat[f][i] = 1


if __name__ == "__main__":
    G1 = cria_grafo(5)
    G2 = cria_grafo_mat(5)
    add_aresta(G1, 0, 1)
    add_aresta(G1, 1, 2)
    add_aresta(G1, 2, 3)
    add_aresta(G1, 3, 4)
    add_aresta(G1, 4, 0)

    add_aresta_mat(G2, 0, 1)
    add_aresta_mat(G2, 1, 2)
    add_aresta_mat(G2, 2, 3)
    add_aresta_mat(G2, 3, 4)
    add_aresta_mat(G2, 4, 0)

    print("Matriz 1:")
    for i in range(len(G1)):
        print(G1[i])
    
    print("Matriz 2:")
    for linha in G2:
        print(linha)

    

    
