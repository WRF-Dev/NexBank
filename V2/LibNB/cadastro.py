from time import sleep
from LibNB.lib import vcpf

def senha(msg):
    while True:
        s=str(input(msg))
        d=(f'{s}'.isascii())
        i=(f'{s}'.isdecimal())
        if len(s)<4 or len(s)>6 or d==False or i==False:
            print('\033[31mErro! Não foi digitado uma senha válida. Tente novamente.\033[m')
        else:
            break
    return s

def cpf(msg):
    while True:
        m=str(input(msg)).replace('-','').replace('.','')
        d=(f'{m}'.isascii())
        i=(f'{m}'.isdecimal())
        if len(m)!=11 or d==False or i==False:
            print('\033[31mCPF INVÁLIDO\033[m')
        else:
            a= vcpf(m)
            if a==False:
                print('\033[31mCPF INVÁLIDO\033[m')
            else:
                break
    return m

def dados(nome):
    try:
        a= open(nome, 'rt')
        a.close()
    except FileNotFoundError:
        return False
    else:
        return True

def criate(nome):
    try:
        a= open(nome, 'wt+')
        a.close()
    except:
        print('Houve um erro na criação do arquivo.')
    else:
        print('Arquivo criado com sucesso.')

def adicionar(nome, user, pas,sal=2000.00):
    try:
        a=open(nome, 'at')
    except:
        print('Erro ao abrir arquivo.')
    else:
        try:
            a.write(f'{user};{pas};{sal};\n')
        except:
            print('\033[31mErro ao cadastrar novo usuário.\033[m')
        else:
            print('\033[32mUsuário cadastrado com sucesso!\033[m')
        finally:
            a.close()

def validador(nome,usuario):
    pess = {}
    cadaU = []
    a = open(nome, 'rt')
    b = a.readlines()
    a.close()
    for c in range(0, len(b)):
        linha = b[c].strip()
        if not linha:
            continue
        dados = linha.split(';')
        pess['User'] = dados[0]
        pess['Senha'] = dados[1]
        cadaU.append(pess.copy())
        pess.clear()
    for c in range(0, len(cadaU)):
        if usuario==cadaU[c]['User']:
            print('\033[32mUsuário já cadastrado\033[m')
            return False
    return True
 

def cadastrar(nome='User.txt'):
    while True:
        tf=dados(nome)
        if tf == False:
            criate(nome)
        else:
            print('\033[32mArquivo encontrado com sucesso.\033[m')
            break
    try:
        a=open(nome, 'at')
    except:
        print('\033[31mErro ao realizar novo cadastro.\033[m')
    else:
        user=cpf('Novo CPF: ')
        x=validador(nome, user)
        if x==True:
            print('-'*30)
            print('Senha apenas numerica; \nMinímo de 4 digitos; \nMáximo 6 digitos;')
            print('-'*30)
            sleep(2)
            while True:
                pas=senha('Senha: ')
                pas1=senha('Confirme a senha: ')
                if pas==pas1:
                    break
                else:
                    print('\033[31mAs senhas não coincidem. Tente novamente.\033[m')
            adicionar(nome, user, pas)
        else:
            print('\033[31mEncerrando cadastro...\033[m')
            sleep (2)
        

#cadastro()
#validador('User.txt','wenner')