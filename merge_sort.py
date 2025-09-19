import time
import pandas as pd
import os
import sys
import matplotlib.pyplot as plt

def salvar_resultados(algoritmo, tamanho, tempo):
    nome_arquivo_csv = 'resultados.csv'
    if os.path.exists(nome_arquivo_csv):
        df = pd.read_csv(nome_arquivo_csv, index_col='Tamanho')
    else:
        df = pd.DataFrame()
        df.index.name = 'Tamanho'
    df.loc[tamanho, algoritmo] = tempo
    df.to_csv(nome_arquivo_csv, float_format='%.15f')

def carregar_dados_do_arquivo(tamanho):
    nome_arquivo = f"entrada_{tamanho}.txt"
    try:
        with open(nome_arquivo, 'r') as arquivo:
            numeros = [int(linha.strip()) for linha in arquivo]
        print(f"Arquivo '{nome_arquivo}' carregado com sucesso.")
        return numeros
    except FileNotFoundError:
        print(f"AVISO: Arquivo '{nome_arquivo}' não foi encontrado. Este tamanho será pulado.")
        return None

def merge_sort(arr):
    if len(arr) > 1:
        meio = len(arr) // 2
        L = arr[:meio]
        R = arr[meio:]

        merge_sort(L)
        merge_sort(R)

        i = j = k = 0

        while i < len(L) and j < len(R):
            if L[i] < R[j]:
                arr[k] = L[i]
                i += 1
            else:
                arr[k] = R[j]
                j += 1
            k += 1

        while i < len(L):
            arr[k] = L[i]
            i += 1
            k += 1

        while j < len(R):
            arr[k] = R[j]
            j += 1
            k += 1

def gerar_grafico_individual(algoritmo):
    print(f"\n--- Gerando gráfico de desempenho para {algoritmo} ---")
    nome_arquivo_csv = 'resultados.csv'
    
    pasta_graficos = 'graficos'

    if not os.path.exists(pasta_graficos):
        os.makedirs(pasta_graficos)
        print(f"Pasta '{pasta_graficos}' criada com sucesso.")

    try:
        df = pd.read_csv(nome_arquivo_csv)
        df_algoritmo = df[['Tamanho', algoritmo]].dropna()

        if df_algoritmo.empty:
            print("Não há dados suficientes para gerar o gráfico.")
            return

        plt.style.use('seaborn-v0_8-whitegrid')
        fig, ax = plt.subplots(figsize=(10, 6))

        ax.plot(df_algoritmo['Tamanho'], df_algoritmo[algoritmo], marker='o', linestyle='-', label=algoritmo)
        
        ax.set_xlabel('Tamanho da Entrada (N)', fontsize=12)
        ax.set_ylabel('Tempo de Execução (segundos)', fontsize=12)
        ax.set_title(f'Desempenho do {algoritmo}', fontsize=14)
        ax.legend()
        plt.grid(True)
        
        nome_arquivo_grafico = f"grafico_{algoritmo.lower().replace(' ', '_')}.png"
        caminho_completo = os.path.join(pasta_graficos, nome_arquivo_grafico)
        
        plt.savefig(caminho_completo)
        print(f"Gráfico individual salvo em: '{caminho_completo}'")

    except (FileNotFoundError, KeyError):
        print(f"Não foi possível gerar o gráfico. Verifique se o arquivo '{nome_arquivo_csv}' e a coluna '{algoritmo}' existem.")

if __name__ == "__main__":
    sys.setrecursionlimit(200010)

    tamanhos_para_testar = [10, 100, 1000, 5000, 10000, 50000, 100000, 200000]
    nome_do_algoritmo = "Merge Sort"

    print(f"--- Iniciando Análise do {nome_do_algoritmo} ---")
    
    for tamanho in tamanhos_para_testar:
        print(f"\n-------------------------------------------------")
        print(f"Buscando arquivo para N = {tamanho}")
        
        lista_numeros = carregar_dados_do_arquivo(tamanho)
        
        if lista_numeros:
            inicio = time.time()
            merge_sort(lista_numeros)
            fim = time.time()
            tempo_execucao = fim - inicio
            print(f">>> Tempo de execução para N={tamanho}: {tempo_execucao:.6f} segundos.")
            salvar_resultados(nome_do_algoritmo, tamanho, tempo_execucao)
            print("Resultado salvo em resultados.csv")
    
    gerar_grafico_individual(nome_do_algoritmo)

    print("\n--- Análise concluída! ---")