# 1) Crie uma classe chamada Livro com um construtor que aceita os parâmetros titulo, autor e ano_publicacao. Inicie um atributo chamado disponivel como True por padrão.

# 2) Na classe Livro, adicione um método especial __str__ que retorna uma mensagem formatada com o título, autor e ano de publicação do livro. Crie duas instâncias da classe Livro e imprima essas instâncias.

# 3) Adicione um método de instância chamado emprestar à classe Livro que define o atributo disponivel como False. Crie uma instância da classe, chame o método emprestar e imprima se o livro está disponível ou não.

# 4) Adicione um método estático chamado verificar_disponibilidade à classe Livro que recebe um ano como parâmetro e retorna uma lista dos livros disponíveis publicados nesse ano.

# 5) Crie um arquivo chamado biblioteca.py e importe a classe Livro neste arquivo.

# 6) No arquivo biblioteca.py, empreste o livro chamando o método emprestar e imprima se o livro está disponível ou não após o empréstimo.

# 7) No arquivo biblioteca.py, utilize o método estático verificar_disponibilidade para obter a lista de livros disponíveis publicados em um ano específico.

# 8) Crie um arquivo chamado main.py, importe a classe Livro e, no arquivo main.py, instancie dois objetos da classe Livro e exiba a mensagem formatada utilizando o método __str__.

class Livro():
    def __init__(self, titulo, autor, ano_publicacao ):
        self.titulo = titulo
        self.autor = autor
        self.ano_publicacao  = ano_publicacao 
        self.disponivel = True 

    def __str__(self):
        return f'O autor {self.autor}, publicou o livro {self.titulo}, no ano de {self.ano_publicacao} e na loja está {self.disponivel}'

    def emprestar(self):
        self.disponivel = False

    @staticmethod
    def verificar_disponibilidade(ano):
        livros_disponiveis = [livro for livro in Livro.livros if livro.ano_publicacao == ano and livro.disponivel]
        return livros_disponiveis

livro1 = Livro('Pai rico pai pobre', 'Robert', 2000)
livro2 = Livro('Mais esperto que o diabo', 'Captinha', 2010)

print(livro1)
print(livro2)

print()
print('_____________________________________________')
print()

livro3 = Livro('A ceia', 'Rafael Montes', 2015)
print(f"Antes de emprestar: Livro disponível? {livro3.disponivel}")
livro3.emprestar()
print(f"Depois de emprestar: Livro disponível? {livro3.disponivel}")

print()
print('_____________________________________________')
print()

Livro.livros = [livro1, livro2, livro3]