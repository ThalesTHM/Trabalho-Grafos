from collections import defaultdict, deque
import heapq

# Questão comum a todas — leitura do grafo a partir do arquivo.txt
def ler_arestas(caminho='arquivo.txt'):
    arestas = []
    with open(caminho, 'r') as f:
        for linha in f:
            u, v = map(int, linha.strip().split())
            arestas.append((u, v))
    return arestas


# Questão 3 — Construir grafo invertido (transposto)
def grafo_invertido(arestas):
    invertido = defaultdict(list)
    for u, v in arestas:
        invertido[v].append(u)
    return invertido


# Questão 5 — BFS no grafo invertido a partir de um vértice
def bfs_invertido(grafo_inv, inicio):
    visitados = set()
    fila = deque([inicio])
    visitados.add(inicio)
    while fila:
        atual = fila.popleft()
        for viz in grafo_inv.get(atual, []):
            if viz not in visitados:
                visitados.add(viz)
                fila.append(viz)
    return len(visitados) - 1  # ignora ele mesmo


# Questão 1 — Encontrar os 2 alunos mais alcançáveis (com maior número de predecessores indiretos)
def mais_alcancados(g_inv, total=29):
    alcances = []
    for aluno in range(1, total + 1):
        count = bfs_invertido(g_inv, aluno)
        alcances.append((aluno, count))
    alcances.sort(key=lambda x: -x[1])
    return alcances[:2]


# Questão 6 — Fecho transitivo usando algoritmo de Warshall (versão booleana)
def warshall(n, arestas):
    matriz = [[0] * n for _ in range(n)]
    for u, v in arestas:
        matriz[u - 1][v - 1] = 1
    for k in range(n):
        for i in range(n):
            for j in range(n):
                matriz[i][j] = matriz[i][j] or (matriz[i][k] and matriz[k][j])
    return matriz


# Questão 13 — Com pesos: ler arestas ponderadas (se arquivo tiver 3 valores por linha)
def ler_arestas_pesadas(caminho='arquivo.txt'):
    arestas = []
    with open(caminho, 'r') as f:
        for linha in f:
            partes = linha.strip().split()
            if len(partes) == 2:
                u, v = map(int, partes)
                peso = 1  # peso padrão
            else:
                u, v, peso = int(partes[0]), int(partes[1]), float(partes[2])
            arestas.append((u, v, peso))
    return arestas


# Questão 13 — Dijkstra para dependência ponderada (alcance com custo mínimo)
def construir_grafo_ponderado(arestas_pesadas):
    grafo = defaultdict(list)
    for u, v, peso in arestas_pesadas:
        grafo[u].append((v, peso))
    return grafo

def dijkstra(grafo, origem):
    dist = {v: float('inf') for v in grafo}
    dist[origem] = 0
    heap = [(0, origem)]
    while heap:
        custo, atual = heapq.heappop(heap)
        for viz, peso in grafo.get(atual, []):
            novo_custo = custo + peso
            if novo_custo < dist.get(viz, float('inf')):
                dist[viz] = novo_custo
                heapq.heappush(heap, (novo_custo, viz))
    return dist


# Execução geral (exemplo para testar tudo)
if __name__ == '__main__':
    # Leitura do grafo
    arestas = ler_arestas()
    g_inv = grafo_invertido(arestas)

    print("=== Questão 1: Dois alunos com melhor desempenho ===")
    top2 = mais_alcancados(g_inv)
    for aluno, qtd in top2:
        print(f"Aluno {aluno} é alcançado por {qtd} outros alunos")

    print("\n=== Questão 5: BFS no grafo invertido ===")
    teste = int(input("Digite um vertice: "))
    
    print(f"Número de alunos que alcançam o aluno {teste}: {bfs_invertido(g_inv, teste)}")

    print("\n=== Questão 6: Fecho Transitivo (Warshall) ===")
    matriz = warshall(29, arestas)
    print("Trecho da matriz (linha 0):")
    print(matriz[0])  # exemplo: o que o aluno 1 alcança

    print("\n=== Questão 13: Dijkstra com pesos ===")
    # Se quiser testar pesos, coloque as arestas como: 1 2 3.5 no arquivo
    arestas_pesadas = ler_arestas_pesadas()
    grafo_peso = construir_grafo_ponderado(arestas_pesadas)
    origem = 1
    distancias = dijkstra(grafo_peso, origem)
    print(f"Distâncias mínimas a partir do aluno {origem}:")
    for destino, dist in sorted(distancias.items()):
        print(f"{origem} → {destino} = {dist}")
