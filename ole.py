# Lista para armazenar os alunos e notas
alunos = []

# Laço para cadastrar 10 alunos
for i in range(10):
    print(f"\nCadastro do {i+1}º aluno")

    # Pedindo o nome do aluno
    nome = input("Digite o nome do aluno: ")

    notas = []

    # Laço para as 3 notas
    for j in range(3):

        # Entrada inicial da nota
        nota = float(input(f"Digite a {j+1}ª nota de {nome}: "))

        # Validação usando while
        while nota < 0 or nota > 10:
            print("Nota inválida! Digite uma nota entre 0 e 10.")
            nota = float(input(f"Digite novamente a {j+1}ª nota: "))

        notas.append(nota)

    # Salvando aluno e notas
    alunos.append([nome, notas])

# Exibindo os resultados
print("\n===== RESULTADO FINAL =====")

for aluno in alunos:
    print(f"Aluno: {aluno[0]}")
    print(f"Notas: {aluno[1]}")
    print(f"Média: {sum(aluno[1]) / 3:.2f}")
    print("-" * 30)
