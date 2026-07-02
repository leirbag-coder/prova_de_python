alunos = []

print("[SISTEMA DE CADASTRO DO GABRIEL]\n")

while True:
    print("Cadastro - 1\nConferir Alunos Cadastrados - 2\nApagar aluno - 3\nSair - 4\n")
    escolha = int(input("Escolha uma das opções: "))


    if escolha == 1:

        nome = input("Digite o nome do aluno")
        idade = input("Digite a idade do aluno")
        faltas = input("Digite o número de faltas")
        nota1 = int(input("Digite a primeira nota"))
        nota2 = int(input("Digite a segunda nota"))
        nota3 = int(input("Digite a terceira nota"))
        nota4 = int(input("Digite a quarta nota"))

        media = (nota1 + nota2 + nota3 + nota4)/ 4

        if media >= 7:
            print("APROVADO")
        elif media >= 5:
            print("RECUPERAÇÃO")
        else:
            print("REPROVADO")

        alunos.append((
            nome,idade,faltas,nota1,nota2,nota3,nota4,media
        ))

    elif escolha == 2:
        print(alunos)

    elif escolha == 3:
        print(alunos)
        escolha = input("Digite quem você deseja remover: ")
        NumIndx = alunos.index(escolha)

        for i in range(1,8):
            alunos.remove(NumIndx)

        print("Aluno Excluído com sucesso!")

    elif escolha == 4:
        break

    else:
        print("Escolha uma das opções disponiveis\n")
        continue
