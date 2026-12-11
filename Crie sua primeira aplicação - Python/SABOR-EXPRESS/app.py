import os

restaurantes = [{'nome': 'La sushi', 'categoria': 'Japonesa', 'ativo': False}, 
                {'nome': 'The Tomato', 'categoria': 'Italiano',  'ativo': True},
                {'nome': 'Bela Redondinha', 'categoria': 'Pizzaria',  'ativo': True}]

def exibir_nome_programa():
    '''Essa função exibe na tela o nome do programa'''
    print("""​​​​​Ｓａｂｏｒ ｅｘｐｒｅｓｓ 
    """)

def exibir_opcoes():
    '''Essa função exibe as opções do menu principal'''
    print('1. Cadastrar restaurante')
    print('2. Listar restaurante')
    print('3. Alterar status do restaurante')
    print('4. Sair\n')

def finalizar_app():
    '''Essa função finaliza o app quando o usuáiro digita a opção finalizar'''
    exibir_subtitulo('Finalizar app')

def voltar_menu_principal():
    '''Essa função retorna ao menu principal'''
    input('\nDigite a tecla "enter" para voltar para o menu principal: ')
    main()

def invalido():
    '''Função que retorna erro quando não há opção válida'''
    print('Opção inválida\n')
    voltar_menu_principal()

def exibir_subtitulo(texto):
    '''Função que exibe o subtitulo'''
    os.system('cls')
    linha = '*' * (len(texto))
    print(linha)
    print(texto)
    print(linha)
    print()

def cadastrar_restaurante():
    '''Essa função é responsável por cadastrar um novo restaurante    
    Inputs: 
        - Nome do restaurante
        - Categoria
    Outputs:
        - Adiciona um novo restaurante a lista de restaurantes

    '''
    exibir_subtitulo('Cadastrando restaurantes')
    nome_restaurante = input('Digite o nome do restaurante: ')
    categoria = input(f'Digite o nome da categoria do restaurante {nome_restaurante}: ')
    dados_resturante = {'nome': nome_restaurante, 'categoria': categoria, 'ativo': False}
    restaurantes.append(dados_resturante)
    print(f'Restaurante "{nome_restaurante}" cadastrado com sucesso!')
    voltar_menu_principal()

def listar_restaurante():
    '''Função que lista os restaurantes'''
    exibir_subtitulo('Listando restaurantes')
    print(f'{'Nome do restaurante'.ljust(22)} | {'Categoria'.ljust(20)} | {'Status'}')
    for restaurante in restaurantes:
        nome_restaurante = restaurante['nome']
        categoria_restaurante = restaurante['categoria']
        ativo = 'Ativado' if restaurante['ativo'] else 'Desativado'
        print(f'- {nome_restaurante.ljust(20)} | {categoria_restaurante.ljust(20)} | {ativo}')
    voltar_menu_principal()

def alterar_status_restaurante():
    '''Função que altera o status do restaurante'''
    exibir_subtitulo('Alterando status do restaurante')
    listar_restaurante()
    nome_restaurante = input('Digite o nome do restaurante que deseja alterar o status: ')
    restaurante_encontrado = False
    for restaurante in restaurantes:
        if nome_restaurante == restaurante['nome']:
            restaurante_encontrado = True
            restaurante['ativo'] = not restaurante['ativo']
            mensagem = f'O resturante {nome_restaurante} foi ativado com sucesso' if restaurante['ativo'] else f'O resturante {nome_restaurante} foi desativado com sucesso'
            print(mensagem)
    if not restaurante_encontrado:
        print('O restaurante não foi encontrado')
    voltar_menu_principal()

def escolher_opcao():
    '''Função que escolhe as opções do menu principal'''
    try:
        opcao_escolhida = int(input('Escolha uma opção: '))
        print(f'Você escolheu a opção {opcao_escolhida}')

        if opcao_escolhida == 1:
            print('Cadastrar restaurante')
            cadastrar_restaurante()
        elif opcao_escolhida == 2:
            print('Listar restaurantes')
            listar_restaurante()
        elif opcao_escolhida == 3:
            alterar_status_restaurante()
        elif opcao_escolhida == 4:
            print('Você escolheu sair...')
            finalizar_app()
        else:
            invalido()
    except:
        invalido()

def main():
    ''' Função principal que inicia o programa '''
    os.system('cls')
    exibir_nome_programa()
    exibir_opcoes()
    escolher_opcao()

if __name__ == '__main__':
    main()