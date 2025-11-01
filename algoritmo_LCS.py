def lcs_dynamic_programming(S1: str, S2: str) -> (int, str):
    """
    Calcula o comprimento e a própria Maior Subsequência Comum (LCS) 
    entre duas strings S1 e S2 usando Programação Dinâmica.

    Complexidade de Tempo: O(m * n)
    Complexidade de Espaço: O(m * n)
    """
    m = len(S1)
    n = len(S2)

    # 1. Inicializar a matriz DP (tabela)
    # L[i][j] armazenará o comprimento da LCS de S1[0...i-1] e S2[0...j-1]
    L = [[0] * (n + 1) for _ in range(m + 1)]

    # 2. Preencher a tabela DP (Bottom-Up)
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            
            # Caso 1: Match (os caracteres atuais são iguais)
            if S1[i - 1] == S2[j - 1]:
                # Adiciona 1 ao comprimento da LCS do subproblema diagonal superior-esquerdo
                L[i][j] = L[i - 1][j - 1] + 1
            
            # Caso 2: Mismatch (os caracteres atuais são diferentes)
            else:
                # Pega o comprimento máximo da LCS dos subproblemas superior (ignora S1[i-1]) 
                # ou esquerdo (ignora S2[j-1])
                L[i][j] = max(L[i - 1][j], L[i][j - 1])

    # O comprimento total da LCS está em L[m][n]
    lcs_length = L[m][n]
    
    # 3. Reconstruir a Subsequência Comum (Traceback)
    lcs_string = ""
    i, j = m, n
    
    # Percorre a matriz do canto inferior direito até a origem
    while i > 0 and j > 0:
        
        # Se os caracteres casam (movimento diagonal: L[i][j] > L[i-1][j] e L[i][j] > L[i][j-1])
        if S1[i - 1] == S2[j - 1]:
            # Este é um caractere da LCS. Adiciona e move na diagonal.
            lcs_string = S1[i - 1] + lcs_string # Prepend para ordem correta
            i -= 1
            j -= 1
        
        # Se não casam, move para a célula que deu o maior valor (máximo)
        elif L[i - 1][j] > L[i][j - 1]:
            # O valor veio da célula superior. Move para cima (ignora S1[i-1]).
            i -= 1
        else:
            # O valor veio da célula esquerda. Move para a esquerda (ignora S2[j-1]).
            j -= 1
            
    return lcs_length, lcs_string


# --- Exemplo de Uso ---
string1 = "AGGTAB"
string2 = "GXTXAYB"

comprimento, lcs = lcs_dynamic_programming(string1, string2)

print(f"String 1: {string1}")
print(f"String 2: {string2}")
print(f"Comprimento da LCS: {comprimento}")
print(f"LCS: {lcs}")

# Exemplo 2
string3 = "ABCBDAB"
string4 = "BDCABA"
comprimento2, lcs2 = lcs_dynamic_programming(string3, string4)

print("\n--- Exemplo 2 ---")
print(f"String 1: {string3}")
print(f"String 2: {string4}")
print(f"Comprimento da LCS: {comprimento2}")
print(f"LCS: {lcs2}")