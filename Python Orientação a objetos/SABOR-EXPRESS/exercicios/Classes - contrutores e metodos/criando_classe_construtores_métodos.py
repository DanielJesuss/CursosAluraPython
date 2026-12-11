# 1) Crie uma classe chamada `ContaBancaria` com um construtor que aceita os parâmetros _titular e saldo. Inicie o atributo ativo como False por padrão.
# 2) Na classe ContaBancaria, adicione um método especial `__str__` que retorna uma mensagem formatada com o _titular e o saldo da conta. Crie duas instâncias da classe e imprima essas instâncias.   
# 3) Adicione um método de classe chamado `ativar_conta` à classe `ContaBancaria` que define o atributo ativo como `True`. Crie uma instância da classe, chame o método de classe e imprima o valor de ativo.
# 4) Refatore a classe `ContaBancaria` para utilizar a abordagem "pythonica" na criação de atributos. Utilize propriedades, se necessário.

class ContaBancaria():
    def __init__(self, titular, saldo):
        self.titular = titular
        self.saldo = saldo
        self._ativo = False


    def __str__(self):
        return f'Olá {self.titular}, o seu saldo bancário é: {self.saldo}'

    def ativar_conta(self):
        self._ativo = True

conta1 = ContaBancaria('Daniel', 245)
conta2 = ContaBancaria('João', 650)
conta3 = ContaBancaria('José', 0)

print(conta1)
print(conta2)
print()
print(f'Antes de ativar a conta do José')
print(f'Conta ativa? {conta3._ativo}')
conta3.ativar_conta()
print(f'Depois de ativar a conta')
print(f'Conta ativa? {conta3._ativo}')
print(conta3)
print()
print('__________________________________________')
print()

# 5) Crie uma instância da classe e imprima o valor da propriedade titular.
# 6) Crie uma classe chamada `ClienteBanco` com um construtor que aceita 5 atributos. Instancie 3 objetos desta classe e atribua valores aos seus atributos através do método construtor.

class ContaBancariaPythonica():
    def __init__(self, titular, saldo):
        self._titular = titular
        self._saldo = saldo
        self._ativo = False

    @property
    def saldo(self):
        return self._saldo

    @property
    def titular(self):
        return self._titular
    @property
    def ativo(self):
        return self._ativo

    def ativar_conta(self):
        self._ativo = True

conta4 = ContaBancariaPythonica('Maria', 600)
print(f'Titular da conta $: {conta4._titular}')

print()
print('__________________________________________')
print()

# 7) Crie um método de classe para a conta `ClienteBanco`

class ClienteBanco():
    def __init__(self, nome, idade, cidade, cpf, profissao):
        self.nome = nome
        self.idade = idade
        self.endereco = cidade
        self.cpf = cpf
        self.profissao = profissao

    @classmethod
    def criar_conta(cls, titular, saldo_inicial):
        conta = ContaBancariaPythonica(titular, saldo_inicial)
        return conta

cliente1 = ClienteBanco('Daniel', 22, 'São Paulo', 55544422233, 'Analista de TI')
cliente2 = ClienteBanco('Eduardo', 40, 'Minas Gerais', 11122233344, 'RH')
cliente3 = ClienteBanco('Rafael', 31, 'São Paulo', 44455566633, 'Financiero')

conta_cliente1 = ClienteBanco.criar_conta("Ana", 2000)
print(f"Conta de {conta_cliente1.titular} criada com saldo inicial de R${conta_cliente1.saldo}")