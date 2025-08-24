def adicionar_aluno(turma, nome, idade):
    """Adiciona um novo aluno ao dicionário turma"""
    turma[nome] = idade
    print(f"Aluno {nome} adicionado com sucesso!")

def listar_alunos(turma):
    """Lista todos os alunos da turma"""
    if not turma:
        print("Nenhum aluno cadastrado.")
    else:
        print("\n--- Lista de Alunos ---")
        for nome, idade in turma.items():
            print(f"Nome: {nome}, Idade: {idade}")

def remover_aluno(turma, nome):
    """Remove um aluno pelo nome"""
    if nome in turma:
        del turma[nome]
        print(f"Aluno {nome} removido com sucesso!")
    else:
        print(f"Aluno {nome} não encontrado.")

def main():
    turma = {}  # dicionário vazio

    while True:
        print("\n--- MENU ---")
        print("1 - Adicionar aluno")
        print("2 - Listar alunos")
        print("3 - Remover aluno")
        print("4 - Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            nome = input("Digite o nome do aluno: ")
            idade = int(input("Digite a idade do aluno: "))
            adicionar_aluno(turma, nome, idade)

        elif opcao == "2":
            listar_alunos(turma)

        elif opcao == "3":
            nome = input("Digite o nome do aluno a ser removido: ")
            remover_aluno(turma, nome)

        elif opcao == "4":
            print("Saindo do sistema...")
            break

        else:
            print("Opção inválida! Tente novamente.")

if __name__ == "__main__":
    main()
