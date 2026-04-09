# Configuração da quantidade de entrevistados (mude para 50 na versão final)
TOTAL_ENTREVISTADOS = 50

# Contadores para as respostas
excelente = 0
ruim = 0

print(" PESQUISA DE SATISFAÇÃO TUDOWEB ")

# Estrutura de repetição para coletar os dados
for i in range(1, TOTAL_ENTREVISTADOS + 1):
    print(f"\nEntrevistado nº {i}:")
    
    nome = input("Digite seu nome: ")
    idade = input("Digite sua idade: ")
    
    print("Opinião sobre o atendimento:")
    print("1: EXCELENTE | 2: BOM | 3: RUIM")
    opiniao = input("Sua resposta: ")

    # Estrutura de decisão para contabilizar os votos
    if opiniao == "1":
        excelente += 1
    elif opiniao == "3":
        ruim += 1
    # Opção 2 (BOM) não precisa de contador conforme o enunciado

# Exibição dos resultados finais
print("\n" + "="*30)
print("RESULTADO DA PESQUISA")
print("="*30)
print(f"Quantidade de respostas 'EXCELENTE': {excelente}")
print(f"Quantidade de respostas 'RUIM': {ruim}")
print("="*30)
