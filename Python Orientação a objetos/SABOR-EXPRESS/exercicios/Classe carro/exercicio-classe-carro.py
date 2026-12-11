"""Exercícios"""

# 1) Implemente uma classe chamada Carro com os atributos básicos, como modelo, cor e ano.
#    Crie uma instância dessa classe e atribua valores aos seus atributos.
class Carro:
    def __init__(self, modelo, marca, cor, ano):
        self.modelo = modelo
        self.marca = marca
        self.cor = cor 
        self.ano = ano
# Instanciando um carro e atribuindo valores aos seus atributos

meucarro = Carro(modelo='Corsa', marca='Chevrolet', cor='Cinza', ano='1995')


# 2) Crie uma classe chamada Restaurante com os atributos nome, categoria, ativo e crie mais 2 atributos.
#    Instancie um restaurante e atribua valores aos seus atributos.
class Restaurante:
    def __init__(self, nome, categoria, cidade, estado, ativo=False):
        self.nome = nome
        self.categoria = categoria
        self.cidade = cidade
        self.estado = estado
        self.ativo = ativo
# Instanciando um restaurante e atribuindo valores aos seus atributos

restaurante_pizza = Restaurante(
    nome='Pizza Planet', 
    categoria='Pizzaria', 
    cidade='São Paulo', 
    estado='SP', 
    ativo=True
)    

# 3) Modifique a classe Restaurante adicionando um construtor que aceita nome e categoria como parâmetros
#    e inicia ativo como False por padrão. Crie uma instância utilizando o construtor.
class Restaurante:
    def __init__(self, nome, categoria, cidade, estado, ativo=False):
        self.nome = nome
        self.categoria = categoria
        self.cidade = cidade
        self.estado = estado
        self.ativo = ativo

# Instanciando um restaurante utilizando o construtor
novo_restaurante = Restaurante(nome='Santa Marmita', categoria='Fast Food')


# 4) Adicione um método especial __str__ à classe Restaurante para que, ao imprimir uma instância,
#    seja exibida uma mensagem formatada com o nome e a categoria. Exiba essa mensagem para uma instância de restaurante.
class Restaurante:
    def __init__(self, nome, categoria, cidade, estado, ativo=False):
        self.nome = nome
        self.categoria = categoria
        self.cidade = cidade
        self.estado = estado
        self.ativo = ativo

    def __str__(self):
        return f'{self.nome} | {self.categoria}'

# Exibindo uma instância do restaurante formatada
restaurante_formatado = Restaurante(nome='Bom Sabor', categoria='Tradicional')
print(restaurante_formatado)


# 5) Crie uma classe chamada Cliente e pense em 4 atributos.
#    Em seguida, instancie 3 objetos desta classe e atribua valores aos seus atributos através de um método construtor.

class Cliente:
    def __init__(self, nome, idade, sexo, telefone):
        self.nome = nome
        self.idade = idade
        self.sexo = sexo
        self.telefone = telefone

# Instanciando três objetos da classe Cliente e atribuindo valores aos seus atributos através do construtor

cliente1 = Cliente('Daniel', '22', 'M', '123456789')
cliente2 = Cliente('Gabriel', '30', 'M', '321654987')
cliente3 = Cliente('João', '18', 'M', '321789654')