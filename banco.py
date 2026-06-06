import sqlite3
import random


# 1 passo 1: Use 'With' para conectar ao database (ou criar um) e automaticamente fechar a conexão
with sqlite3.connect('clientes.db') as connection:

    # Passo 2: Cria o Objeto para interagir com o database
    cursor = connection.cursor()

    print('Sucesso!')

    


    






# 1. Criamos e conectamos o Database
#conn = sqlite3.connect('clientes.db')
#cursor = conn.cursor()

# 2. Criamos a tabela
#cursor.execute('''CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, name TEXT, cpf INT, conta INT, valor FLOAT)''')

# 3. Inserindo dados
#user_data = ('max', 1123332, 4586, 400.35)
#cursor.execute("INSERT INTO users (name, cpf, conta, valor) VALUES (?, ?, ?, ?)", user_data)

# 4. Buscando dados
#cursor.execute("SELECT * FROM users")
#for row in cursor.fetchall():
#    print(row)

# 5. Fechando a conexão
#conn.close()



class Banco:
    def _init_(self, nome, cpf, conta, valor):
        self._nome = nome
        self._cpf = cpf
        self._conta = conta
        self._valor = valor

    def saldo(conta):
        numero_conta = conta

        query_saldo = '''SELECT saldo FROM clientes where conta = 429832'''

        # Executa o SQL da variável query_saldo
        cursor.execute(query_saldo)

        # Busca o Registro
        saldo = cursor.fetchone()

        # Imprime resultado
        print(f"Seu saldo disponível: R$ {saldo}")
        

        '''
        cursor.execute("SELECT valor FROM users WHERE name = ?", ("max",))
        usuario = cursor.fetchone()
        print(f"Seu saldo na cornta é de: R$ {usuario}")
        #conn.close()'''

    #Funcao para sacar qualquer valor disponível em conta
    def saque():


        '''
        saque = int(input('Digite um valor para saque?: '))
        cursor.execute("SELECT valor FROM users WHERE name = ?", ("max",))
        valor = cursor.fetchone()
        print(valor)
        if saque > valor[0]:
            print('Saldo insuficiente!')

        elif saque <= valor[0]:
            decremento = valor[0] - saque
            print(decremento)
            cursor.execute("UPDATE users SET valor = ? WHERE name = ?", (decremento, "max"))
            conn.commit()'''
        

    def deposito():
        print('======================================= DEPOSITAR ======================================\n')

        valor = float(input('[*] Qual valor deseja depositar? > '))

        print('\n========================================================================================\n')
        
        print(valor)
        pass

    def transferencia():

        print('===================================== TRANSFERENCIA ====================================\n')

        valor = int(input('[*] Conta Destino > '))
        valor = float(input('[*] Qual valor deseja depositar? > '))

        print('\n========================================================================================\n')

        insert_query = ''''''
    
    def criar_conta():

        nome = str(input('Qual seu nome completo? > '))
        cpf = int(input('Qual seu CPF? > '))

        insert_query = '''INSERT INTO clientes (name, cpf, conta, saldo)
        VALUES(?, ? ,? ,?);'''
        
        numero_conta = random.randint(100000, 999999)
        cadastro_cliente = (nome, cpf, numero_conta, 0)

        cursor.execute(insert_query, cadastro_cliente)

        connection.commit()

    def criar_database():

        tabela = ''' 
        CREATE TABLE IF NOT EXISTS clientes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            cpf INT NOT NULL,
            conta INT NOT NULL, 
            saldo FLOAT NOT NULL)'''

        # Chama o Objeto cursor e executa a variável 'tabela' com o sql dentro
        cursor.execute(tabela)

        # Confirma(salva) as alterações no banco de dados
        connection.commit()

        # print('Tabela users criada com sucesso!')

#Banco.saque()
