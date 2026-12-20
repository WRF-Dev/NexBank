from LibNB.cadastro import cadastrar
from LibNB.lib import vcpf

def linha():
    print('-'*30)

def lint(msg):
    ok = False
    while True:
        try:
            n=int(input(msg))
        except (ValueError, TypeError):
            print('\033[31mErro! Não foi digitado um valor válido. Tente novamente.\033[m')
        else:
            if n<=0 or n>=4:
                print('\033[31mErro! Não foi digitado um valor válido. Tente novamente.\033[m')
            else:
                ok=True
        if ok==True:
            break
    return n

def lsaldo(user,arq='User.txt'):
    try:
        a= open(arq, 'rt')
        b=a.readlines()
        a.close()
    except FileNotFoundError:
        print('\033[31mNenhum usuário cadastrado.\033[m')
    else:
        for c in range (0,len(b)):
            linha=b[c].strip()
            if not linha:
                continue
            dado=linha.split(';')
            if dado[0]==user:
                return float(dado[2])
            else:
                continue
        print('\033[31mUsuário não encontrado\033[m')
        return False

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
            a=vcpf(m)
            if a==False:
                print('\033[31mCPF INVÁLIDO\033[m')
            else:
                break
    return m

def login(user, nome='User.txt'):
    try:
        a= open(nome, 'rt')
        b=a.readlines()
        a.close()
    except FileNotFoundError:
        print('\033[31mNenhum usuário cadastrado.\033[m')
        return 'nada'
    else:
        for c in range (0,len(b)):
            linha=b[c].strip()
            if not linha:
                continue
            dado=linha.split(';')
            if dado[0]==user:
                return True
            else:
                continue
        print('\033[31mUsuário não encontrado\033[m')
        return False

def loginS(user, senha, nome='User.txt'):
    a= open(nome, 'rt')
    b=a.readlines()
    a.close()
    for c in range (0,len(b)):
        linha=b[c].strip()
        if not linha:
            continue
        dado=linha.split(';')
        if dado[0]==user:
            if dado[1]==senha:
                return True
            else:
                print('\033[31mSenha incorreta.\033[m')
                return False


def inicial():
    con=0
    while True:
        linha()
        print(f'\033[34m{'NEXBANK':^30}')
        print(f'{'smart financial technology':^30}\033[m')
        linha()
        print('[1] Entrar \n[2] Cadastrar \n[3] Sair')
        o=lint('Opção: ')
        if o==1:
            while True:
                linha()
                u=cpf('Usuario: ')
                l=login(u)
                if l==True:
                    while True:
                        s=senha('Senha: ')
                        a=loginS(u,s)
                        if a==False:
                            con+=1
                        if a==True:
                            sal=lsaldo(u)
                            print('\033[32mIniciando sessão...\033[m')
                            return [u,s,sal]
                        if con==3:
                            print('\033[31mSeção encerrada por excesso de tentativas.\033[m')
                            return False
                elif l== 'nada':
                    break
                else:
                    print('\033[31mTente novamente.\033[m')

        if o==2:
            cadastrar()
        if o==3:
            return False
