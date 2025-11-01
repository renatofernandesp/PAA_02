import heapq
import math

# Valor que representa uma aresta "infinita" ou não permitida
INF = float('inf')

# ----------------------------------------------------
# ESTRUTURA PARA REPRESENTAR O ESTADO (NÓ DA ÁRVORE)
# ----------------------------------------------------

class Node:
    """Representa um nó na árvore de estados do Branch and Bound."""
    def __init__(self, bound, cost, level, path, reduced_matrix):
        # Limite Inferior (Lower Bound): Custo mínimo garantido para qualquer
        # tour que comece com este caminho parcial.
        self.bound = bound
        
        # Custo Atual (Current Cost): Custo total do caminho parcial (path).
        self.cost = cost
        
        # Nível na Árvore: Número de cidades já visitadas.
        self.level = level 
        
        # Caminho Parcial: Lista de cidades visitadas até este nó.
        self.path = path
        
        # Matriz de Custo Reduzida: Matriz usada para calcular o bound do próximo nível.
        self.reduced_matrix = reduced_matrix

    def __lt__(self, other):
        # Sobrecarga para comparação no Heapq (Fila de Prioridade)
        # Permite que o heapq encontre o nó com o menor 'bound'.
        return self.bound < other.bound

# ----------------------------------------------------
# FUNÇÕES AUXILIARES DE CÁLCULO DE BOUND (Limites)
# ----------------------------------------------------

def reduce_row(matrix, n):
    """Reduz a matriz subtraindo o mínimo de cada linha e retorna o custo da redução."""
    cost = 0
    row_min = [INF] * n
    
    # 1. Encontra o mínimo de cada linha (exceto INF)
    for i in range(n):
        for j in range(n):
            if matrix[i][j] != INF:
                row_min[i] = min(row_min[i], matrix[i][j])
    
    # 2. Subtrai o mínimo de cada linha e acumula o custo
    for i in range(n):
        if row_min[i] != INF and row_min[i] > 0:
            cost += row_min[i]
            for j in range(n):
                if matrix[i][j] != INF:
                    matrix[i][j] -= row_min[i]
    return cost

def reduce_col(matrix, n):
    """Reduz a matriz subtraindo o mínimo de cada coluna e retorna o custo da redução."""
    cost = 0
    col_min = [INF] * n

    # 1. Encontra o mínimo de cada coluna (exceto INF)
    for j in range(n):
        for i in range(n):
            if matrix[i][j] != INF:
                col_min[j] = min(col_min[j], matrix[i][j])

    # 2. Subtrai o mínimo de cada coluna e acumula o custo
    for j in range(n):
        if col_min[j] != INF and col_min[j] > 0:
            cost += col_min[j]
            for i in range(n):
                if matrix[i][j] != INF:
                    matrix[i][j] -= col_min[j]
    return cost

def calculate_initial_bound(matrix, n):
    """Calcula o limite inferior inicial a partir da matriz original."""
    # Cria uma cópia da matriz para redução
    reduced_matrix = [row[:] for row in matrix]
    
    # Redução das linhas
    row_reduction_cost = reduce_row(reduced_matrix, n)
    
    # Redução das colunas
    col_reduction_cost = reduce_col(reduced_matrix, n)
    
    initial_bound = row_reduction_cost + col_reduction_cost
    
    return initial_bound, reduced_matrix

# ----------------------------------------------------
# ALGORITMO PRINCIPAL (BRANCH AND BOUND)
# ----------------------------------------------------

def tsp_branch_and_bound(cost_matrix):
    """Resolve o TSP usando Branch and Bound com Limite Inferior de Redução de Matriz."""
    n = len(cost_matrix)
    
    # 1. Configuração Inicial (Nó Raiz)
    
    # O nó raiz começa na cidade 0.
    start_city = 0
    
    # Calcula o limite inferior inicial para a matriz completa
    initial_bound, reduced_matrix_root = calculate_initial_bound(cost_matrix, n)
    
    # O nó raiz não tem custo de caminho (cost = 0)
    root = Node(
        bound=initial_bound, 
        cost=0, 
        level=0, 
        path=[start_city], 
        reduced_matrix=reduced_matrix_root
    )
    
    # Fila de Prioridade (Min-Heap) para a estratégia Least Cost Branch and Bound
    pq = [root]
    
    final_path = []
    min_cost = INF

    # 2. Loop Principal (Exploração e Poda)
    while pq:
        # Pega o nó com o menor Limite Inferior
        current_node = heapq.heappop(pq)
        
        # Poda 1: Se o limite inferior do nó atual for maior ou igual ao
        # melhor custo encontrado até agora, a subárvore não precisa ser explorada.
        if current_node.bound >= min_cost:
            continue

        u = current_node.path[-1] # Última cidade visitada
        current_level = current_node.level
        
        # 3. Condição de Parada (Nó Folha / Solução Candidata)
        if current_level == n - 1:
            # O caminho tem n-1 arestas (visitou n cidades, faltando apenas o retorno)
            
            # A aresta final deve ser de u para 0 (cidade inicial)
            
            # Custo do caminho parcial + custo da aresta final
            final_cost = current_node.cost + cost_matrix[u][start_city]
            
            if final_cost < min_cost:
                min_cost = final_cost
                # Adiciona o retorno ao caminho para formar o tour completo
                final_path = current_node.path + [start_city] 
            
            continue # Próximo nó no heap

        # 4. Branching (Expansão do Nó)
        
        # Tenta estender o caminho parcial para todas as cidades v não visitadas
        for v in range(n):
            if v not in current_node.path:
                
                # 4a. Criação da nova matriz reduzida (Cópia e Modificação)
                new_matrix = [row[:] for row in current_node.reduced_matrix]
                
                # 4b. Custo do novo caminho parcial (current_cost + cost_matrix[u][v])
                current_path_cost = current_node.cost + cost_matrix[u][v]
                
                # 4c. Cálculo do Limite Inferior (Bound)
                
                # (i) O custo da aresta [u][v] já foi "pago" na redução. 
                #     O custo de transição é o valor na matriz reduzida.
                #     Como o Branch and Bound usa a propriedade de que o custo real
                #     é o custo do nó pai + custo da transição + custo da nova redução
                
                
                # Custo da aresta (u, v) na matriz original
                arc_cost = cost_matrix[u][v]
                
                # O novo limite inferior é o bound do nó pai + custo da aresta (u,v) + custo da redução
                # Na prática, usamos: bound_pai + (valor_na_matriz_reduzida) + custo_nova_reducao
                
                # Penaliza o custo da transição [u][v] na matriz reduzida do pai
                transition_cost = current_node.reduced_matrix[u][v]
                
                # Novo Bound preliminar
                new_bound = current_node.bound + transition_cost 

                # Bloqueia as arestas para a matriz (u -> v)
                
                # Bloqueia a linha da cidade de origem u
                for j in range(n):
                    new_matrix[u][j] = INF
                
                # Bloqueia a coluna da cidade de destino v
                for i in range(n):
                    new_matrix[i][v] = INF
                    
                # Bloqueia a aresta de retorno v -> u (para evitar subtours de tamanho 2)
                # Note: Aresta [v][u] é bloqueada apenas se n > 2.
                new_matrix[v][start_city] = INF
                
                # (ii) Realiza uma nova redução na matriz modificada
                reduction_cost = 0
                reduction_cost += reduce_row(new_matrix, n)
                reduction_cost += reduce_col(new_matrix, n)
                
                # Bound final do novo nó
                final_new_bound = new_bound + reduction_cost
                
                # 4d. Poda 2: Verifica se o novo nó deve ser gerado
                if final_new_bound < min_cost:
                    
                    new_path = current_node.path + [v]
                    
                    child_node = Node(
                        bound=final_new_bound,
                        cost=current_path_cost,
                        level=current_level + 1,
                        path=new_path,
                        reduced_matrix=new_matrix
                    )
                    heapq.heappush(pq, child_node)

    return min_cost, final_path

# ----------------------------------------------------
# EXEMPLO DE USO
# ----------------------------------------------------

# Matriz de Custo (4 cidades - 0, 1, 2, 3)
# Baseado em um exemplo clássico de redução de matriz (Levitin, cap. 12)
COST_MATRIX = [
    [INF, 20, 30, 10, 11],
    [15, INF, 16, 4, 2],
    [3, 5, INF, 2, 4],
    [19, 6, 18, INF, 3],
    [16, 4, 7, 16, INF]
]

MIN_COST, PATH = tsp_branch_and_bound(COST_MATRIX)

# Ajuste do PATH para corresponder aos índices de cidades 1, 2, 3...
# O algoritmo usa 0, 1, 2, 3...
adjusted_path = [c + 1 for c in PATH]


print("--- Problema do Caixeiro Viajante (Branch and Bound - Redução de Matriz) ---")
print(f"Número de Cidades (n): {len(COST_MATRIX)}")
print(f"Custo Mínimo do Tour: {MIN_COST}")
print(f"Melhor Tour (Cidades 1-n): {adjusted_path}")