# 26/11/2026 - Daniel

"""Exercícios"""

"""1 - Solicite ao usuário que insira um número e, em seguida, use uma estrutura if else para determinar se o número é par ou ímpar."""

entrada = int(input('Digite um numero: '))

if entrada % 2 == 0:
    print('Este número é par')
elif entrada % 2 != 0:
    print('Este número é impar')

"""2 - Pergunte ao usuário sua idade e, com base nisso, use uma estrutura if elif else para classificar a idade em categorias de acordo com as seguintes condições:
    Criança: 0 a 12 anos;
    Adolescente: 13 a 18 anos;
    Adulto: acima de 18 anos.
"""

idade = int(input('Digite a sua idade: '))

if idade <= 12:
    print('Criança')
elif 12 < idade < 18 :
    print('Adolescente')
elif idade >= 18:
    print('Adulto')

"""3 - Solicite um nome de usuário e uma senha e use uma estrutura if else para verificar se o nome de usuário e a senha fornecidos correspondem aos valores esperados determinados por você. """

usuario_cadastrado = 'DanielJesus'
senha_cadastrada = '123'

usuario = input('Usuario: ')
senha = input('Senha: ')

if usuario == usuario_cadastrado and senha == senha_cadastrada:
    print(f'Usuário logado, bem vindo {usuario}')
else:
    print('Usuário ou senha incorreta')


"""4 - Solicite ao usuário as coordenadas (x, y) de um ponto qualquer e utilize uma estrutura if elif else para determinar em qual quadrante do plano cartesiano o ponto se encontra de acordo com as seguintes condições:
    Primeiro Quadrante: os valores de x e y devem ser maiores que zero;
    Segundo Quadrante: o valor de x é menor que zero e o valor de y é maior que zero;
    Terceiro Quadrante: os valores de x e y devem ser menores que zero;
    Quarto Quadrante: o valor de x é maior que zero e o valor de y é menor que zero;
    Caso contrário: o ponto está localizado no eixo ou origem.
"""

x = float(input('Digite o valor de X: '))
y = float(input('Digite o valor de Y: '))

if x > 0 and y > 0:
    print('Primeiro quadrante')
elif x < 0 and y > 0:
    print('Segundo quadrante')
elif x < 0 and y < 0:
    print('Terceiro quadrante')
elif x > 0 and y < 0:
    print('Quarto quadrante')
else:
    print('Ponto localizado fora do eixo')


