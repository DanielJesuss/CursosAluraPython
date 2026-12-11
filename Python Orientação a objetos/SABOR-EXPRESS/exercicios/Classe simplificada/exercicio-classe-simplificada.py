class Musica:
    musicas = []

    def __init__(self, nome, artista, duracao):
        self.nome = nome
        self.artista = artista
        self.duracao = duracao
        Musica.musicas.append(self)

    def __str__(self):
        return f'{self.nome} | {self.artista} | {self.duracao}'

    def listar_musicas():
        for musica in Musica.musicas:
            print(f'{musica.nome} | {musica.artista} | {musica.duracao} minutos')

musica1 = Musica('Tomara', 'Pablo', 5)
musica2 = Musica('Homem não chora', 'Pablo', 3)
musica3 = Musica('Bilu bilu', 'Pablo', 4)

Musica.listar_musicas()