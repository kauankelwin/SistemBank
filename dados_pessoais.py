import sqlite3
import hashlib
import requests

with sqlite3.connect('clientes.db') as connection:

    cursor = connection.cursor()

class Cliente:
    def __init__(self, nome, cpf, senha, data_nascimento):
        self.__nome = nome
        self.__cpf = cpf
        self.__senha = senha
        self.__data_nascimento = data_nascimento
        


    def consulta():
        pass

    def update():
        pass

    def cadastro(nome, cpf, nascimento, cep2):

        with sqlite3.connect('clientes.db') as connection:

            cursor = connection.cursor()

            dados = (nome, cpf, nascimento)
            inserir_dados_db_clientes = '''INSERT INTO clientes(nome, cpf, nascimento) VALUES(?, ?, ?)'''
            cursor.execute(inserir_dados_db_clientes, dados)

            dados_cep = Endereco.validar_cep(cep2)

            cliente_id = cursor.lastrowid
            cursor.execute('''INSERT INTO endereco(rua, bairro, cidade, cep, uf, usuario_id) 
                           VALUES(?, ?, ?, ?, ?, ?)''',(*dados_cep, cliente_id))
            

            connection.commit()

    def dados_cliente():
        print('=========================== Ficha Cadastral ==============================')
        print('= Nome: ....................... ')
        print('= CPF: ........................ ')
        print('= Data de Nascimento: ......... ')
        print('=============================== Endereco =================================')
        print('= Logradouro: ................. ')
        print('= Bairro: ..................... ')
        print('= Cidade: ..................... ')
        print('= UF: ......................... ')
        print('= N°: ......................... ')
        print('= Complemento: ................ ')
        print('=========================== Dados Bancarios ==============================')
        print('= N° da Conta: ................ ')
        print('= Saldo: ...................... ')
        print('= Prejuízo: ................... ')
        print('==========================================================================')




class Endereco:
    def __init__(self, rua, bairro, cidade, casa, cep):
        self.__rua = rua
        self.__bairro = bairro
        self.__cidade = cidade
        self.__casa = casa
        self.__cep = cep

    def validar_cep(cep):

        url = f"https://viacep.com.br/ws/{cep}/json/"

        dados = requests.get(url).json()

        if "erro" not in dados:
            
            logradouro = dados["logradouro"]
            bairro = dados["bairro"]
            localidade = dados["localidade"]
            cepd = dados["cep"]
            uf = dados["uf"]
            return logradouro, bairro, localidade, cepd, uf
        
        else:
            print("CEP não encontrado.")
        

    def inserir_endereco():
        pass

    def alterar_endereco():
        pass
        