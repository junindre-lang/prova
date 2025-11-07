class Pessoa:
    def __init__(self, nome, email, senha):
        self.nome = nome
        self.__email = email
        self.__senha = senha

    @property
    def email(self):
        return self.__email

    @email.setter
    def email(self, novo_email):
        self.__email = novo_email

    @property
    def senha(self):
        return self.__senha

    @senha.setter
    def senha(self, nova_senha):
        self.__senha = nova_senha

