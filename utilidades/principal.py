from bibliotecario.bibliotecario import Bibliotecario
from bibliotecario.cliente import Cliente
from bibliotecario.livro import Livro

dados_do_bibliotecario = []
atual_bibliotecario = Bibliotecario(None, '123', 'biliotecapublica@RN.edu.br', '134JR')
dados_do_bibliotecario.append(atual_bibliotecario)
livro = Livro('Memorias do subsolo', 'fiodor dostoievski', 'romance', '15', 2)



def menu_bibliotecario(novo_bibliotecario):




    while True:
        print('\n-------------------biblioteca Tentente Ananias--------------------\n')
        print('1.login bibliotecário')
        print('2.login cliente🧑‍🦰')
        print('3.sair')

        op = int(input('digite a opção desejada:'))

        if op == 3:
            break

        elif op == 1:
            print('\n=================seja bem-vindo ao sistema====================\n')

            nome = input('digite o seu nome:').strip()
            senha = input('digite a sua senha:').strip()
            email = input('digite o seu email:').strip()
            cadastro = input('digite o seu cadastro:').strip()



            bibliotecario_encontrado = None

            for j in dados_do_bibliotecario:
                if cadastro == j._Bibliotecario__cadastro:
                    bibliotecario_encontrado = j
                    break

            if bibliotecario_encontrado:
                if senha == '123' and email == 'biliotecapublica@RN.edu.br':

                    print(f'biliotecário {nome} logado com sucesso!')


                    while True:
                        print(f'\n============= Seja bem-vindo {nome}=============\n')

                        print('1.cadastrar clientes')
                        print(' 2.cadastrar livros')
                        print('3.listar livros')
                        print('4.livros emprestados')
                        print('5.hitórico de clientes')
                        print('0.sair')

                        op_teca = int(input('digite a opção desejada:'))

                        if op_teca == 0:
                            print('saindo')
                            break
                        elif op_teca == 1:

                            bibliotecario_encontrado.cadastrar_cliente()

                        elif op_teca == 2:

                            bibliotecario_encontrado.cadastrar_livro()

                        elif op_teca == 3:
                            bibliotecario_encontrado.listar_livro()

                        elif op_teca == 4:
                            bibliotecario_encontrado.listar_emprestimos()

                        elif op_teca == 5:

                            bibliotecario_encontrado.listar_cliente()

                else:
                    print('email ou senha incorretos')

            else:
                print('cadastro não encontrado!')

        elif op ==2:

                print('\n================bem-vindo ao menu do cliente=============\n')
                nome = input('digite o seu nome aqui:')
                email = input('digite o seu nome aqui:')
                cpf = input('digite o seu cpf aqui:')

                if len(cpf) < 11:
                        print('o cpf está incorreto')
                        while len(cpf) != 11:
                            cpf = input('digite o seu cpf')
                            print('o cpf está correto!')

                senha = input('digite a sua senha aqui:')

                cliente_logado = None
                lista_clientes = novo_bibliotecario.cliente

                for i in lista_clientes:
                    if nome == i.nome:
                        cliente_logado = i
                        break
                    if cliente_logado:
                        if email.lower() == i._Pessoa__email.lower() and cpf == i._Cliente__cpf:
                            print(f'cliente {nome} encontrado')

                        if senha == i._Pessoa__senha:
                            cliente_logado = i

                if cliente_logado:
                    print(f'\n==============seja bem-vindo {cliente_logado.nome}=============\n')



                    while True:
                        print('1.pedir livro')
                        print('2.devolver livro')
                        print('0.sair')

                        op = int(input('digite a opção desejada:'))

                        if op == 0:
                            print('...saindo')
                            break

                        elif op == 1:
                            Cliente.pegar_emprestado(novo_bibliotecario.pratileira, cliente_logado)
                            livro.diminuir_livro(qtd=livro.quantidade)

                        elif op == 2:
                            Cliente.devolver_livro(novo_bibliotecario.pratileira, cliente_logado)





menu_bibliotecario(atual_bibliotecario)








