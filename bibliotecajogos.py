class Jogo:
    def __init__(self, nome, genero, ano):
        self.nome = nome
        self.genero = genero
        self.ano = ano

jogos = []

def cadastro():
    nome = input("Digite o nome do jogo: ")
    genero = input("Digite o gênero: ")
    ano = int(input("Digite o ano de lançamento do jogo: "))
    novo_jogo = Jogo(nome, genero, ano)
    jogos.append(novo_jogo)

def biblioteca():
    for j in jogos:
        print(j.nome)
        print(j.genero)
        print(j.ano)
        print("------------------------")


def menu ():
    while True:
        print("""
            1 - Cadastrar jogo
            2 - Mostrar biblioteca
            3 - sair
            """)
        opcao = int(input("Digite uma opção: "))
        if opcao == 1:
            cadastro()
        elif opcao == 2:
            biblioteca()
        elif opcao == 3:
            break 
        else:
            print("opção inválida!") 

menu()
