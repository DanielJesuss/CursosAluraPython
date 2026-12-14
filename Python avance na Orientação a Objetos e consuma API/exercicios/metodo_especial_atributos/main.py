# 5) Em um arquivo chamado main.py, importe a classe Carro.
# 6) No arquivo main.py, instancie três objetos da classe Carro com diferentes características, como marca, modelo e cor.

from carro import Carro

carro1 = Carro(marca='Chevrollet', modelo='Corsa', cor='Prata')
carro2 = Carro(marca='Chevrollet', modelo='Celta', cor='Preto')
carro3 = Carro(marca='Chevrollet', modelo='Camaro', cor='Amarelo')

print(f'Modelo: {carro1.modelo.ljust(8)} | Marca: {carro1.marca.ljust(8)} | Cor: {carro1.cor}')
print(f'Modelo: {carro2.modelo.ljust(8)} | Marca: {carro2.marca.ljust(8)} | Cor: {carro2.cor}')
print(f'Modelo: {carro3.modelo.ljust(8)} | Marca: {carro3.marca.ljust(8)} | Cor: {carro3.cor}')
