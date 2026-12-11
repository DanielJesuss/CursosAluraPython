from modelos.avaliacao import Avaliacao

class Restaurante:
    ''' Representa um restaurante e suas caracteristicas '''
    restaurantes = []

    def __init__(self, nome, categoria):   
        '''' Inicializa uma instancia de Restaurante
        Parametros: 
            - nome (str) - O nome do restaurante
            - categoria (str) - A categoria do restaurante
        '''
        self._nome = nome.title()
        self._categoria = categoria.title()
        self._ativo = False
        self.avaliacao = []
        Restaurante.restaurantes.append(self)

    def __str__(self):
        '''Retorna uma representação em string do restaurante'''
        return f'{self._nome} | {self._categoria}'

    @classmethod
    def listar_restuarantes(cls):
        '''Exibe uma lista formatada de todos os restaurantes'''
        print(f'{'Nome do Restaurante'.ljust(25)} | {'Categoria'.ljust(25)}| {'Avaliação'.ljust(25)} | {'Status'}')
        for restaurante in cls.restaurantes:
            print(f'{restaurante._nome.ljust(25)} | {restaurante._categoria.ljust(24)} | {str(restaurante.media_avaliacoes).ljust(25)} | {restaurante.ativo}')

    @property
    def ativo(self):
        '''Retorna o status em simbolo do estado de atividade do restaurante'''
        return '☒ Ativo' if self._ativo else '☐ Desativado'

    def alternar_estado(self):
        '''Retorna o estado de atividade do restaurante'''
        self._ativo = not self._ativo

    def receber_avaliacao(self, cliente, nota):
        '''Registra uma avaliação para o restaurante
            Parametros:
                - cliente (str) - Nome do cliente
                - nota (float) - Nota atribuida ao restaurante (1 a 5)
        '''
        if 0 < nota <= 5:
            avaliacao = Avaliacao(cliente, nota)
            self.avaliacao.append(avaliacao)

    @property
    def media_avaliacoes(self):
        '''Calcula e retorna a média da avaliação do restaurante'''
        if not self.avaliacao:
            return f'-'
        
        soma_nota = sum(avaliacao._nota for avaliacao in self.avaliacao)
        quantidade_notas = len(self.avaliacao)
        media = round(soma_nota / quantidade_notas, 1)
        return media
    