from .pessoa import Pessoa


cliente = []
class Cliente(Pessoa):
    def __init__(self, nome, email, cpf, senha):
        super().__init__(nome,email, senha)
        self.__cpf = cpf
        self.emprestimos = []


    @property
    def cpf(self):
        return self.__cpf
    @cpf.setter
    def cpf(self, novo_cpf):
        self.__cpf = novo_cpf

    @classmethod
    def pegar_emprestado(cls,  lista_livros, cliente_ativo ):
        print(f'====bem-vindo a pratileira=====')

        for livro_a in lista_livros:
            print(f'livro:{livro_a.nome}')
            print(f'tem {livro_a.quantidade}')
            print(f'autor:{livro_a.autor}')
            print(f'classificação do livro;{livro_a.classificação}')
            print('------------------------------------------------')

        nome = input('digite o nome do livro:')
        idade = int(input('digite a sua idade:'))

        livro_encontrado = None


        for livro in lista_livros:
            if nome == livro.nome and idade >= livro.classificação:
                if livro.quantidade > 0:
                    livro_encontrado = livro

                if idade >= livro.classificação:
                    print(f'você  pegou o livro {livro.nome}')

                else:
                    print(f'infelizmente  você não pode pegar esse livro')

                if livro_encontrado:
                    cliente_ativo.emprestimos.append(livro_encontrado)
                    livro_encontrado.quantidade -=1

                    if livro.quantidade == 0:
                        lista_livros.remove(livro)
                        print(f'livro {livro.nome} removido da pratileira')

    @classmethod
    def devolver_livro(cls, lista_livros, cliente_ativo):
            print('============= bem-vindo ao sistema de devolução=============')


            if len(cliente_ativo.emprestimos) == 0:
                print('você não pegou nenhum livro')
                return

            for livro_a in  cliente_ativo.emprestimos:
                print(f'livro:{livro_a.nome}')
                print(f'tem {livro_a.quantidade}')
                print(f'autor:{livro_a.autor}')
                print(f'classificação do livro;{livro_a.classificação}')
                print('------------------------------------------------')


            nome = input('digite o nome do livro que deseja devolver:')

            livro_devolvido = None

            for livro in cliente_ativo.emprestimos:
                if livro.nome.lower() == nome:
                    livro_devolvido = livro
                    break

            if livro_devolvido:
                cliente_ativo.emprestimos.remove(livro_devolvido)
                livro_devolvido.quantidade +=1

                vrificar_lista = False
                for lista_principal in  lista_livros:
                    if lista_principal == livro_devolvido:
                        vrificar_lista = True
                        break

                if vrificar_lista == False:
                    lista_livros.append(livro_devolvido)


                print(f'livro {nome} devolvido com sucesso!')
            else:
                print(f'livro {nome} não encontrado')








