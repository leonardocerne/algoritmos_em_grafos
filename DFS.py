import grafo as gr


def dfs(v, adj, pe, ps, back, pai, t, art):
    t[0] += 1                  # incrementa o tempo global
    pe[v] = t[0]               # tempo de entrada (descoberta) do vértice v

    back[v] = pe[v]            # inicialmente, o menor tempo alcançável é ele mesmo
    filhos = 0                 # contador de filhos na árvore DFS (importante para raiz)

    for w in adj[v]:           # percorre todos os vizinhos w de v
        if pe[w] == 0:         # se w ainda não foi visitado
            pai[w] = v         # define v como pai de w na árvore DFS
            filhos += 1        # incrementa o número de filhos de v

            dfs(w, adj, pe, ps, back, pai, t, art)  # chamada recursiva

            back[v] = min(back[v], back[w])  
            # atualiza o menor tempo alcançável de v com base no filho w

            # caso geral: v não é raiz e w não consegue voltar acima de v
            if pai[v] != -1 and back[w] >= pe[v]:
                art[v] = True  # então v é um vértice de articulação

        elif ps[w] == 0 and w != pai[v]:
            # se w ainda está na pilha (não finalizado) e não é o pai
            # então é uma aresta de retorno (back-edge)
            back[v] = min(back[v], pe[w])  
            # atualiza back[v] com o tempo de descoberta de w

    # caso especial: v é raiz da DFS
    if pai[v] == -1 and filhos >= 2:
        art[v] = True          # raiz com 2 ou mais filhos é articulação

    t[0] += 1                  # incrementa o tempo ao sair de v
    ps[v] = t[0]               # tempo de saída (finalização) de v


def dfs_blocos(v, adj, pe, ps, back, pai, t, pilha):
    # Incrementa o tempo global (t é uma lista para ser mutável)
    t[0] += 1
    
    # Marca o tempo de descoberta do vértice v
    pe[v] = t[0]
    
    # Inicialmente, o menor ancestral alcançável (back) é ele mesmo
    back[v] = pe[v]

    # Percorre todos os vizinhos de v
    for w in adj[v]:
        
        # Se w ainda não foi visitado (não tem tempo de entrada)
        if pe[w] == 0:
            
            # Adiciona a aresta (v, w) na pilha de arestas do DFS
            # Essa pilha será usada para formar os blocos (componentes biconexas)
            pilha.append((v, w))
            
            # Define v como pai de w na árvore DFS
            pai[w] = v 
            
            # Chamada recursiva para explorar w
            dfs_blocos(w, adj, pe, ps, back, pai, t, pilha)
            
            # Atualiza o back de v com base no back do filho w
            # Isso propaga informação de ciclos para cima na árvore
            back[v] = min(back[v], back[w])
            
            # Condição de articulação (ou separação de bloco)
            # Se nenhum vértice da subárvore de w alcança um ancestral de v
            if back[w] >= pe[v]:
                
                # Então encontramos um BLOCO (componente biconexa)
                bloco = []
                
                # Desempilha arestas até chegar na aresta (v, w)
                while True:
                    e = pilha.pop()      # remove a última aresta inserida
                    bloco.append(e)      # adiciona ao bloco atual
                    
                    # Quando chegar na aresta que iniciou esse bloco, para
                    if e == (v, w):
                        break
                
                # Imprime o bloco encontrado
                print("Bloco:", bloco)

        # Caso w já tenha sido visitado E ainda está na pilha de recursão
        # (ps[w] == 0 significa que ainda não terminou a exploração de w)
        # E não é o pai (para evitar considerar a aresta de volta trivial)
        elif ps[w] == 0 and w != pai[v]:
            
            # Adiciona a aresta de retorno (back edge) na pilha
            pilha.append((v, w))
            
            # Atualiza o back[v] com o tempo de descoberta de w
            # pois encontramos um caminho para um ancestral
            back[v] = min(back[v], pe[w])
    
    # Ao terminar de explorar todos os vizinhos de v:
    
    # Incrementa o tempo global novamente
    t[0] += 1
    
    # Marca o tempo de saída (finalização) de v
    ps[v] = t[0]
        
V = 5
G = gr.cria_grafo(V)

gr.add_aresta(G, 0, 1)
gr.add_aresta(G, 1, 2)
gr.add_aresta(G, 2, 4)
gr.add_aresta(G, 4, 3)
gr.add_aresta(G, 3, 1)
pe = [0] * V     # tempo de entrada
ps = [0] * V     # tempo de saída
back = [0] * V   # low/back
pai = [-1] * V   # pai na DFS
t = [0]          # tempo global (como lista)
art = [False]* V # articulações

for v in range(V):
    if pe[v] == 0:
        dfs(v, G, pe, ps, back, pai, t, art)

print("Lista de adj:", G)
print("pe:", pe)
print("ps:", ps)
print("back:", back)
print("pai:", pai)
print("Lista de articulações:", art)