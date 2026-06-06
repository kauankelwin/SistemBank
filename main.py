from banco import Banco
from dados_pessoais import Cliente
from validate_docbr import CPF

# [WARNING]
# [NOTICE] // [notice]
# [SUCESS]
init_cpf = CPF()

def data_user():
    cpf = int(input('Digite seu CPF: > '))
    conta = int(input('Digite sua conta: > '))

    return cpf, conta

def data_cadastro():

    nome = str(input('= Qual o seu nome completo? > '))
    cpf = input("= Qual o seu CPF? > ")
    data_nascimento = str(input('= Qual sua data de nascimento? > '))
    cep = input("= Qual o seu CEP? > ")

    # Cria o novo objeto cpf e atribui o valor debtro da variável cpf
    validar_cpf = init_cpf.validate(cpf)

    if validar_cpf and len(cep) == 8:
        #print(cpf, 'É verdadeiro')
        senha = input('= Digite sua senha: > ')
        senha_validacao = input('= Digite novamente sua senha: > ')

        if senha != senha_validacao:
            print('Senha diferente')
            
        
        else: 
            return nome, cpf, data_nascimento, cep
    
    elif validar_cpf == False:
        print('CPF inválido!')

    elif len(cep) != 8:
        print('CEP informado com quantidade diferente de 8 dígitos!')

print('''=================================== Sistema Bancario ===================================
[1] Depositar
[2] Sacar
[3] Transferencia
[4] Saldo
[5] Criar conta
[6] Cancelar conta
========================================================================================''')

opcoes = int(input('Escolha uma opcao: '))


if opcoes == 1:
    Banco.deposito()

elif opcoes == 2:
    Banco.saque()

elif opcoes == 3:
    Banco.transferencia()

elif opcoes == 4:
    Banco.saldo()

elif opcoes == 5:
    #data_cadastro()
    Cliente.cadastro(*data_cadastro())

elif opcoes == 6:
    Banco.cancelar_Conta()

else:
    print('Opcao Invalida!')
