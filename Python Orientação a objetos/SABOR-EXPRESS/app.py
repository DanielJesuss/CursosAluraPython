from modelos.restaurante import Restaurante

# restaurante_praca = Restaurante('praça', 'Gourmet')
restaurante_pizza = Restaurante('pizza planet', 'Pizzaria')
# restaurante_lapimentinha = Restaurante('La pimentinha', 'Mexicano')
restaurante_pizza.alternar_estado()
#restaurante_lapimentinha.alternar_estado()
restaurante_pizza.receber_avaliacao('Guilherme', 10)
restaurante_pizza.receber_avaliacao('Joana', 8)
restaurante_pizza.receber_avaliacao('Fictor', 2)

def main():
    Restaurante.listar_restuarantes()
    
if __name__ == '__main__':
    main()
