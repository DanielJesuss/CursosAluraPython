"""Exercícios"""
"""1 - Crie uma lista para cada informação a seguir:

Lista de números de 1 a 10;
Lista com quatro nomes;
Lista com o ano que você nasceu e o ano atual.
"""

"""
zerodez = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
quatronome = ['Daniel', 'João', 'Julio', 'Pedro']
anos = [2004, 2026]
"""

"""2 - Crie uma lista e utilize um loop for para percorrer todos os elementos da lista."""
"""
lista = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

for i in lista:
    print(i)
"""
"""3 - Utilize um loop for para calcular a soma dos números ímpares de 1 a 10."""
"""
lista = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
pares = []

for i in lista:
    if i % 2 != 0:
        pares.append(i)
        print(f'{i} é impar')

resultado = sum(pares)  
print(pares)
print(f'O resultado da soma dos números impares é: {resultado}')
"""
"""4 - Utilize um loop for para imprimir os números de 1 a 10 em ordem decrescente."""
"""
lista = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

for i in reversed(lista):
    print(i)
"""
"""5 - Solicite ao usuário um número e, em seguida, utilize um loop for para imprimir a tabuada desse número, indo de 1 a 10."""
"""
numero = int(input('Digite um número: '))

def calcular_tabuada():
    for tabuada in range(0, 11):
        resultado = numero * tabuada
        print(f'{numero} X {tabuada} = {resultado}')
        tabuada += 1

calcular_tabuada()
print('FIM')
"""
"""6 - Crie uma lista de números e utilize um loop for para calcular a soma de todos os elementos. Utilize um bloco try-except para lidar com possíveis exceções."""
"""
lista = [1, 2, 3, 4, 5]

soma = 0

for i in lista:
    resultado = sum(lista)

print(f'O resultado é: {resultado}')
"""
"""7 - Construa um código que calcule a média dos valores em uma lista. Utilize um bloco try-except para lidar com a divisão por zero, caso a lista esteja vazia."""
"""
notas = [10, 8, 8.5, 9, 9.5]

def calcula_media():
    total = sum(notas)
    media = len(notas)
    media_valores = total / media
    print(media_valores)

print(f'O valor da média dos valores é: ')
calcula_media()
"""