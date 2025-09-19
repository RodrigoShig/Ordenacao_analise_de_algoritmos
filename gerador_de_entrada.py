import random

def gerar_e_salvar_entrada(tamanho):
    nome_arquivo = f"entrada_{tamanho}.txt"
    
    lista_numeros = [random.randint(1, 1000000) for _ in range(tamanho)]
    
    try:
        with open(nome_arquivo, 'w') as arquivo:
            for numero in lista_numeros:
                arquivo.write(f"{numero}\n")
        print(f"Arquivo '{nome_arquivo}' com {tamanho} números aleatórios foi gerado com sucesso!")
    except IOError as e:
        print(f"Ocorreu um erro ao escrever no arquivo: {e}")

if __name__ == "__main__":
    print("--- Gerador de Entradas para Algoritmos de Ordenação ---")
    try:
        tamanho_desejado = int(input("Digite o tamanho da entrada que você quer gerar (ex: 10000): "))
        if tamanho_desejado <= 0:
            print("Por favor, insira um número positivo.")
        else:
            gerar_e_salvar_entrada(tamanho_desejado)
    except ValueError:
        print("Entrada inválida. Por favor, digite um número inteiro.")