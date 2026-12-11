"""
class Musica:
    nome = ''
    artista = ''
    duracao = int

musica1 = Musica()
musica1.nome = 'Lonely Day'
musica1.artista = 'System of a Down'
musica1.duracao = 190

musica2 = Musica()
musica2.nome = 'Imagine'
musica2.artista = 'John Lennon'
musica2.duracao = 183

musica3 = Musica()
musica3.nome = 'Shape of You'
musica3.artista = 'Ed Sheeran'
musica3.duracao = 234
"""


"""Exercícios"""
"""1. Atribua o valor 'Italiana' ao atributo categoria da instância restaurante_praca da classe Restaurante."""
"""Acesse o valor do atributo nome da instância restaurante_praca da classe Restaurante."""
"""Verifique o valor inicial do atributo ativo para a instância restaurante_praca e exiba uma mensagem informando se o restaurante está ativo ou inativo."""
"""Acesse o valor do atributo de classe categoria diretamente da classe Restaurante e armazene em uma variável chamada categoria."""
"""Altere o valor do atributo nome para 'Bistrô'."""
"""Crie uma nova instância da classe Restaurante chamada restaurante_pizza com o nome 'Pizza Place' e categoria 'Fast Food'."""
"""Verifique se a categoria da instância restaurante_pizza é 'Fast Food'."""
"""Mude o estado da instância restaurante_pizza para ativo."""
"""Imprima no console o nome e a categoria da instância restaurante_praca."""

class Restaurante:
    nome = ''
    categoria = ''
    ativo = False

restaurante_praca = Restaurante()
restaurante_praca.nome = 'Praça'
restaurante_praca.categoria = 'Gourmet'
restaurante_pizza = Restaurante()

restaurante_praca.categoria = 'Italiano'
nome_do_restaurante = restaurante_praca.nome
categoria = Restaurante.categoria
# restaurante_praca = 'Bistrô'
restaurante_pizza = Restaurante()
restaurante_pizza.nome = 'Pizza Place'
restaurante_pizza.categoria = 'Fast Food'
restaurante_pizza.ativo = True

if restaurante_praca.ativo:
    print('O restaurante está ativo.')
else:
    print('O restaurante está inativo.')

if restaurante_pizza.categoria == 'Fast Food':
    print('A categoria é Fast Food.')
else:
    print('A categoria não é Fast Food.')


print(f'Nome: {restaurante_praca.nome}, Categoria: {restaurante_praca.categoria}')

restaurantes = [restaurante_praca, restaurante_pizza]

print(vars(restaurante_praca))

