# 5) Crie um arquivo chamado biblioteca.py e importe a classe Livro neste arquivo.

# 6) No arquivo biblioteca.py, empreste o livro chamando o método emprestar e imprima se o livro está disponível ou não após o empréstimo.

# 7) No arquivo biblioteca.py, utilize o método estático verificar_disponibilidade para obter a lista de livros disponíveis publicados em um ano específico.

from importando_classe import Livro

livro4 = Livro('Python', 'Ruido', 1995)
print(f'Antes de emprestar: Livro disponivel? {livro4.disponivel}')
livro4.emprestar()
print(f'Depois de emprestar: Livro disponivel? {livro4.disponivel}')

ano_especifico = 2000
livros_disponiveis_ano = Livro.verificar_disponibilidade(ano_especifico)
print(f'Livros disponiveis em {ano_especifico}: {livros_disponiveis_ano}')