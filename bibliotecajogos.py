class Musica:
    def __init__(self, nome, artista, album, genero, ano):
        self.nome = nome
        self.artista = artista
        self.album = album
        self.genero = genero
        self.ano = ano

musicas = []

def cadastro():
    nome = input("Digite o nome da música: ")
    artista = input("Digite o nome do artista: ")
    album = input("Digite o nome do álbum: ")
    genero = input("Digite o gênero: ")
    ano = int(input("Digite o ano de lançamento da música: "))
    nova_musica = Musica(nome, artista, album, genero, ano)
    musicas.append(nova_musica)

def biblioteca():
    if not musicas:
        print("Sua biblioteca está vazia.")
        return
    for m in musicas:
        print(f"Nome: {m.nome}")
        print(f"Artista: {m.artista}")
        print(f"Álbum: {m.album}")
        print(f"Gênero: {m.genero}")
        print(f"Ano: {m.ano}")
        print("-------------------------")


def pesquisar():
    busca = input("Digite o nome da música: ")
    busca = busca.strip().lower()
    if not musicas:
            print("Sua biblioteca está vazia.")
            return
    encontrou = False 
    for m in musicas:
        if busca in m.nome.lower():
            print(f"Nome: {m.nome}")
            print(f"Artista: {m.artista}")
            print(f"Álbum: {m.album}")
            print(f"Gênero: {m.genero}")
            print(f"Ano: {m.ano}")
    
            encontrou = True
    if not encontrou:
        print("Não encontrada.")

def remover():
    busca = input("Digite o nome da música que deseja remover: ")
    busca = busca.strip().lower()
    if not musicas:
            print("Sua biblioteca está vazia.")
            return
    encontrou = False
    for m in musicas:
        if busca == m.nome.lower():
            musicas.remove(m)
            print("Música removida!")
            encontrou = True
            break

    if not encontrou:
        print("Música não encontrada.")
        



def menu ():
    while True:
        print("""
            1 - Cadastrar música
            2 - Mostrar biblioteca
            3 - Pesquisar música
            4 - Remover música
            5 - sair
            """)
        opcao = int(input("Digite uma opção: "))
        if opcao == 1:
            cadastro()
        elif opcao == 2:
            biblioteca()
        elif opcao == 3:
            pesquisar()
        elif opcao == 4:
            remover()
        elif opcao == 5:
            break 
        else:
            print("opção inválida!") 

menu()
