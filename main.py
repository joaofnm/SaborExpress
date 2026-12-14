import os
# lista com dicionario
restaurantes = []

def exibir_nome_do_prgrama():
    print(""""

    ░██████╗░█████╗░██████╗░░█████╗░██████╗░  ███████╗██╗░░██╗██████╗░██████╗░███████╗░██████╗░██████╗
    ██╔════╝██╔══██╗██╔══██╗██╔══██╗██╔══██╗  ██╔════╝╚██╗██╔╝██╔══██╗██╔══██╗██╔════╝██╔════╝██╔════╝
    ╚█████╗░███████║██████╦╝██║░░██║██████╔╝  █████╗░░░╚███╔╝░██████╔╝██████╔╝█████╗░░╚█████╗░╚█████╗░
    ░╚═══██╗██╔══██║██╔══██╗██║░░██║██╔══██╗  ██╔══╝░░░██╔██╗░██╔═══╝░██╔══██╗██╔══╝░░░╚═══██╗░╚═══██╗
    ██████╔╝██║░░██║██████╦╝╚█████╔╝██║░░██║  ███████╗██╔╝╚██╗██║░░░░░██║░░██║███████╗██████╔╝██████╔╝
    ╚═════╝░╚═╝░░╚═╝╚═════╝░░╚════╝░╚═╝░░╚═╝  ╚══════╝╚═╝░░╚═╝╚═╝░░░░░╚═╝░░╚═╝╚══════╝╚═════╝░╚═════╝░

    """)

def menu():
    print('1 - Cadastrar restaurante')
    print('2 - Listar restaurante')
    print('3 - Ativar restaurante')
    print('4 - Sair\n')

def opcao_invalida():
    print("Opição invalida!\n")
    main()
def cadastra_novo_restaurante():
    # exibir_subtitulo("Cadastro de novos restaurantes")
    nome_do_restaurante = str(input("Digite o nome do restaurante que deseja cadastra: "))
    categoria = str(input(f"Digite o nome da categoria do restaurante: {nome_do_restaurante}: "))
    dados_do_restaurante = {'nome': nome_do_restaurante, 'categoria': categoria, 'ativo': False}
    restaurantes.append(dados_do_restaurante)
    print(f"O restaurante {nome_do_restaurante} foi cadastrado com sucesso!")
    main()


def exibir_subtitulo(texto):
    os.system('cls')
    linha = '*' * (len(texto) + texto)
    print(linha)
    print(texto)
    print(linha)
    print()
def alternar_estado_restaurante():
    exibir_subtitulo('Alterando estado do restaurante')
    nome_restaurante = input('Digite o nome do restaurante que deseja alterar o estado: ')
    restaurante_encontrado = False
    for restaurante in restaurantes:
        if nome_restaurante == restaurante['nome']:
            restaurante_encontrado = True
            restaurante['ativo'] = not restaurante['ativo']
            mensagem = f'O restaurante {nome_restaurante} foi ativado com sucesso' if restaurante[
                'ativo'] else f'O restaurante {nome_restaurante} foi desativado com sucesso'
            print(mensagem)

    if not restaurante_encontrado:
        print('O restaurante não foi encontrado.\n')
        menu()
def listarRestaurante():
    for restaurante in restaurantes:
        nome_restaurante = restaurante['nome']
        print(f' - {nome_restaurante}')
    e = str(input("Digite uma [m ou M] para voltar ao menu"))
    if e == "m" or e == "M":
        main()
    else:
        main()
def escolherOpicao():
    try:
        opcao_escolhida = int(input("Escolha uma opção: "))
        print(f'Você escolheu a opção {opcao_escolhida}')
        if opcao_escolhida == 1:
            print("Cadastrar Restaurante")
            cadastra_novo_restaurante()
        elif opcao_escolhida == 2:
            print("Listar Restaurantes")
            listarRestaurante()
        elif opcao_escolhida == 3:
            print("Ativar Resaurante")
            alternar_estado_restaurante()
        elif opcao_escolhida == 4:
            print("Sair\n")
            finalizar_app()
        else:
            opcao_invalida()
    except:
        opcao_invalida()

def finalizar_app():
    os.system("cls")
    # no mac é linux utilizar o clrear ao enfes de cls
    print("Fianlizando o app")

def main():
    os.system('cls')
    exibir_nome_do_prgrama()
    menu()
    escolherOpicao()

if __name__ == '__main__':
    main()