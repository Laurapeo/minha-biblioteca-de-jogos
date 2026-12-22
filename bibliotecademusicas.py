class Musica:
    def __init__(self, nome, artista, album, genero, ano):
        self.nome = nome
        self.artista = artista
        self.album = album
        self.genero = genero
        self.ano = ano

def exibir_musica(m):
    print(f"Nome: {m.nome}")
    print(f"Artista: {m.artista}")
    print(f"Álbum: {m.album}")
    print(f"Gênero: {m.genero}")
    print(f"Ano: {m.ano}")
    print("-------------------------")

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
        exibir_musica(m)

def pesquisar():
    busca = input("Digite o nome da música: ")
    busca = busca.strip().lower()
    if not musicas:
            print("Sua biblioteca está vazia.")
            return
    encontrou = False 
    for m in musicas:
        if busca in m.nome.lower():
            exibir_musica(m)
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


def atualizar():
    busca = input("Digite o nome da música: ")
    busca = busca.strip().lower()
    if not musicas:
        print("Sua biblioteca está vazia.")
        return
    encontrou = False 
    for m in musicas:
        if busca in m.nome.lower():
            exibir_musica(m)
            encontrou = True 
            verificar = input("Essa é a música que você deseja editar? (s/n): ")
            verificar = verificar.strip().lower()
            if verificar == "s":
                while True:
                    print("""
                        1 - Editar nome
                        2 - Editar artista
                        3 - Editar album
                        4 - Editar gênero
                        5 - Editar ano
                        6 - sair
                        """)
                    opcao = int(input("Digite uma opção para editar: "))
                    if opcao == 1:
                        novo_nome = input("Digite o novo nome: ")
                        m.nome = novo_nome
                    elif opcao == 2:
                        novo_artista = input("Digite o nome do novo artista: ")
                        m.artista = novo_artista
                    elif opcao == 3:
                        novo_album = input("Digite o nome do novo álbum: ")
                        m.album = novo_album
                    elif opcao == 4:
                        novo_genero = input("Digite o nome do novo gênero: ")
                        m.genero = novo_genero
                    elif opcao == 5:
                        novo_ano = int(input("Digite o novo ano: "))
                        m.ano = novo_ano
                    elif opcao == 6:
                        break
                    else:
                        print("Opção inválida.")
                return  
            elif verificar == "n":
                return   
    if not encontrou:
        print("Não encontrada.")
            

def menu ():
    while True:
        print("""
            1 - Cadastrar música
            2 - Mostrar biblioteca
            3 - Pesquisar música
            4 - Remover música
            5 - Atualizar música
            6 - sair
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
            atualizar()
        elif opcao == 6:
            break 
        else:
            print("opção inválida!") 

menu()
