class Livro:
    def __init__(self, nome, autor, genero, classificação, quantidade ):
        self.nome = nome
        self.autor = autor
        self.genero = genero
        self.classificação = classificação
        self.quantidade = quantidade


    def diminuir_livro(self, qtd):
        if self.quantidade >= qtd:
            self.quantidade -= qtd
        else:
            print(f'quantidade insuficiente')