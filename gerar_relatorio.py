import pandas as pd
import matplotlib.pyplot as plt
from tabulate import tabulate

def gerar_relatorio():
    
    nome_arquivo_csv = 'resultados.csv'
    
    try:
        df = pd.read_csv(nome_arquivo_csv)
    except FileNotFoundError:
        print(f"ERRO: O arquivo '{nome_arquivo_csv}' não foi encontrado.")
        print("Execute primeiro os scripts de análise (ex: analise_bubble_sort.py) para gerar os dados.")
        return

    
    print("--- Tabela Comparativa de Tempos de Execução (em segundos) ---")
    num_algoritmos = len(df.columns) - 1
    formatos = ["g"] + [".8f"] * num_algoritmos
    print(tabulate(df, headers='keys', tablefmt='grid', showindex=False, floatfmt=formatos))
    print("\n--- Gerando gráfico comparativo... ---")

    x = df['Tamanho']

    plt.style.use('seaborn-v0_8-whitegrid') 
    fig, ax = plt.subplots(figsize=(12, 8)) 

    for coluna in df.columns:
        if coluna != 'Tamanho':
            ax.plot(x, df[coluna], marker='o', linestyle='-', label=coluna)

    ax.set_xlabel('Tamanho da Entrada (N)', fontsize=14)
    ax.set_ylabel('Tempo de Execução (segundos) - Escala Logarítmica', fontsize=14)
    ax.set_title('Comparativo de Desempenho de Algoritmos de Ordenação', fontsize=16)
    ax.legend(title='Algoritmos')
    
    ax.set_yscale('log')
    ax.set_xscale('log')

    nome_grafico = 'grafico_comparativo.png'
    plt.savefig(nome_grafico)
    
    print(f"Gráfico salvo como '{nome_grafico}'.")
    plt.show()

if __name__ == "__main__":
    gerar_relatorio()