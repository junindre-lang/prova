from bibliotecario.pessoa import Pessoa
from bibliotecario.livro import Livro
from bibliotecario.cliente import Cliente

class Bibliotecario(Pessoa):
    def __init__(self, nome, senha, email, cadastro):
        super().__init__(nome, senha, email)
        self.__cadastro = cadastro
        self.pratileira = []
        self.cliente = []


    @property
    def cadastro(self):
        return self.__cadastro

    @cadastro.setter
    def cadastro(self, novo_cadastro):
        self.__cadastro = novo_cadastro

    def cadastrar_livro(self):
        print('-----bem-vindo------')
        nome = input('digite o nome do livro:')
        autor = input('qual o nome do autor do livro:')
        genero = input('qual o genero do livro:')
        classificacao = int(input('qual a classificação do livro:'))
        quantidade = int(input('quantos livros são:'))

        livro = Livro(nome, autor, genero, classificacao, quantidade)
        self.pratileira.append(livro)
        print(f'o livro {nome} foi cadastrado com sucesso!')

    def cadastrar_cliente(self):
        print('-----cadastro de clientes-----')
        nome =  input('didite seu nome aqui:')
        email = input('digite o seu email aqui:')
        cpf = input('digite o seu cpf:')
        if len(cpf) < 11:
            print('o cpf está incorreto')
            while len(cpf) != 11:
                cpf = input('digite o seu cpf')
                print('o cpf está correto!')

        senha = int(input('digite a sua senha:'))
        confirme_senha =  int(input('digite a sua senha:'))

        while  confirme_senha != senha or senha == '':
            senha = int(input('digite a sua senha (não pode estar vazia):'))
            confirme_senha = int(input('digite a sua senha:'))

        if senha == '':
            print('A senha não pode ser vazia. Tente novamente.')

        elif confirme_senha != senha :
            print('As senhas não coincidem! Por favor, digite novamente.')

        else:
            print('Senha definida com sucesso!')


        cliente = Cliente(nome, email, cpf, senha)
        self.cliente.append(cliente)


    def listar_livro(self):
        if self.pratileira == '':
            print('a pretileira está vazia')
        else:
            for i in range(len(self.pratileira)):
                    livro = self.pratileira[i]
                    print(f'livro {livro.nome}')
                    print(f'autor: {livro.autor}')
                    print(f'genero: {livro.genero}')
                    print(f'classificação: {livro.classificação}')
                    print(f'quantidade:{livro.quantidade}')

    def listar_cliente(self):
        for cliente in self.cliente:
            print(f'Nome: {cliente.nome}')
            print(f'Email: {cliente.email}')
            print(f'CPF: {cliente._Cliente__cpf}')

    def listar_emprestimos(self):

        livro_emprestados = 0

        for cliente in self.cliente:

            if len(cliente.emprestimos) > 0:
                clt_emprestimos = len(cliente.emprestimos)
                livro_emprestados += clt_emprestimos

                print(f'o cliente:{cliente.nome}, cpf:{cliente.cpf}')

                contador_de_livros = 1

                for livro_emprestados in cliente.emprestimos:
                    print(f' o cliente pegou um livro: {contador_de_livros} ')
                    print(f' o nome do livro escolhido é: {livro_emprestados.nome}')
                    print(f' o autor é:{livro_emprestados.autor}')

        if livro_emprestados == 0:
            print('nenhum livro foi emprestado')

dados_do_bibliotecario = []
atual_bibliotecario = Bibliotecario(None, '123', 'biliotecapublica@RN.edu.br', '134JR')
dados_do_bibliotecario.append(atual_bibliotecario)
