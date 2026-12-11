class Pessoa:
    def __init__(self, nome='', idade='', profissao=''):
        self.nome = nome.title()
        self.idade = idade
        self.profissao = profissao.title()

    def __str__(self):
        return f'Pessoa: "{self.nome}", trabalha na função de: "{self.profissao}" e tem {self.idade} anos'

    def aniversario(self):
        self.idade += 1

    @property
    def saudacao(self):    
        if self.profissao:
            print(f'Olá, sou {self.nome}, tenho {self.idade} anos e trabalho como {self.profissao}')
        else:
            print(f'Olá, sou {self.nome}, tenho {self.idade} anos')

pessoa1 = Pessoa(nome='Daniel', idade=22, profissao='Analista de T.I.')
pessoa2 = Pessoa(nome='Rafael', idade=18, profissao='Estagiário')
pessoa3 = Pessoa(nome='Bruno', idade=30, profissao='Arquiteto')

print('Informações inciais: ')
print(pessoa1)
print(pessoa2)
print(pessoa3)
print()

pessoa1.aniversario()
pessoa3.aniversario()

print("Informações após aniversário:")
print(pessoa1)
print(pessoa3)
print()

print(pessoa1.saudacao)
print(pessoa2.saudacao)
print(pessoa3.saudacao)