from grafo import cria_grafo, add_aresta

def cria_grafo_mat(n):
    return [[0] * n for _ in range(n)]


def add_aresta_mat(mat, i, f):
    mat[i][f] = 1
    mat[f][i] = 1


def visitar(v, mat, marca, t):
    '''
    DFS recursiva em matriz de adjacencia
    '''
    t += 1
    print("visitando o vertice", v, "no tempo", t)
    marca[v] = 1

    n = len(mat)
    for m in range(n):
        if mat[v][m] == 1 and marca[m] == 0:
            t = visitar(m, mat, marca, t)
    
    return t


def conexo(mat):
    n = len(mat)
    marca = [0] * n
    t = visitar(0, mat, marca, 0)
    return t == n


if __name__ == "__main__":
    G = cria_grafo_mat(5)
    add_aresta_mat(G, 0, 1)
    add_aresta_mat(G, 1, 2)
    add_aresta_mat(G, 2, 3)
    add_aresta_mat(G, 3, 4)
    add_aresta_mat(G, 4, 0)

    print(conexo(G))

    
