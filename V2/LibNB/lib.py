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

def lint2(msg):
    ok = False
    while True:
        try:
            n=int(input(msg))
        except (ValueError, TypeError):
            print('\033[31mErro! Não foi digitado um valor válido. Tente novamente.\033[m')
        else:
            if n<=0 or n>=7:
                print('\033[31mErro! Não foi digitado um valor válido. Tente novamente.\033[m')
            else:
                ok=True
        if ok==True:
            break
    return n

def meni():
    linha()
    print(f'\033[34m{'NEXBANK':^30}')
    print(f'{'smart financial technology':^30}\033[m')
    linha()

def lint1(msg):
    while True:
        s=str(input(msg))
        d=(f'{s}'.isascii())
        i=(f'{s}'.isdecimal())
        if len(s)<4 or len(s)>6 or d==False or i==False:
            print('\033[31mErro! Não foi digitado uma senha válida. Tente novamente.\033[m')
        else:
            break
    return s

def valor(msg):
    while True:
        try:
            n=str(input(msg)).replace(',','.')
            m=n.split('.')
        except (ValueError, TypeError):
            print('\033[31mValor inválido\033[m')
        else:
            if n.count('_')>0 or n.count('e')>0 or n.count('E')>0:
                print('\033[31mValor inválido\033[m')
            else:    
                while True:
                    try:
                        len(m[1])
                    except IndexError:
                        m.append('00')
                        break
                    else:
                        break
                if len(m)>2 or len(m[1])>2:
                    print('\033[31mValor inválido\033[m')
                else:
                    try:
                        n=float(n)
                    except ValueError:
                        print('\033[31mValor inválido\033[m')
                    else:
                        if 0<n<float('inf'):
                            break
                        else:
                            print('\033[31mValor inválido\033[m')
    return n

def cpf(chave):
    d=(f'{chave}'.isascii())
    i=(f'{chave}'.isdecimal())
    if len(chave)!=11 or d==False or i==False:
        print('\033[31mChave pix INVÁLIDA\033[m')
        return 'invalida'
    else:
        a=vcpf(chave)
        if a==False:
            print('\033[31mChave pix INVÁLIDA\033[m')
            return 'invalida'
        else:
            return chave

def cell(msg):
    try:
        msg= int(msg)
    except:
        print('\033[31mChave pix INVÁLIDA\033[m')
        return 'invalida'
    else:
        msg= str(msg)
        if len(msg)!=11:
            print('\033[31mChave pix INVÁLIDA\033[m')
            return 'invalida'
        else:
            return msg

def email(email):
    a=(f'{email}'.count('@'))
    e=(f'{email}'.count(' '))
    if a!=1 or e!=0:
        print('\033[31mChave pix INVÁLIDA\033[m')
        return 'invalida'
    else:
        n=(f'{email}'.split('@'))
        if not n[0]:
            print('\033[31mChave pix INVÁLIDA\033[m')
            return 'invalida'
        if n[1].count('.')==0:
            print('\033[31mChave pix INVÁLIDA\033[m')
            return 'invalida'
        else:
            m=n[1].split('.')
            for l in range (0,len(m)):
                if not m[l]:
                    print('\033[31mChave pix INVÁLIDA\033[m')
                    return 'invalida'
            x=n[0].split('.')
            for z in range (0,len(x)):
                if not x[z]:
                    print('\033[31mChave pix INVÁLIDA\033[m')
                    return 'invalida'
    return email


def key(msg):
    linha()
    print(f'{'TIPO DE PIX':^30}')
    linha()
    print('[1] CPF \n[2] Telefone \n[3] Email')
    linha()
    t=lint('Opção: ')
    linha()
    if t==1 or t==2:
        while True:
            chave=str(input(msg)).replace('.','').replace(',','').replace('(','').replace(')','').replace('-','').replace(' ','')
            if t==1:
                chave= cpf(chave)
                if chave != 'invalida':
                    break
            if t==2:
                chave= cell(chave)
                if chave!= 'invalida':
                    break
    elif t==3:
        while True:
            chave=str(input(msg))
            chave= email(chave)
            if chave != 'invalida':
                break
    return chave

def saldo(sal,val):
    if sal<val:
        print('\033[31mSaldo insuficiente\033[m')
    else:
        return True

def password(msg,pas):
    cont=0
    while True:
        p=lint1(msg)
        if p!=pas:
            print('\033[31mSenha inválida\033[m')
            cont+=1
        else:
            break
        if cont==3:
            print('\033[31mEncerrando por excesso de tentativas.\033[m')
            return False
    return True

def agencia(msg):
    ag=str(input(msg))
    x= ag.isdecimal()
    y= ag.isascii()
    if x==False or y==False or len(ag)!=4:
        print('\033[31mAgencia bancaria inválida\033[m')
        return 'invalida'
    else:
        return ag

def conta(msg):
    con=str(input(msg))
    x= con.isascii()
    y= con.isdecimal()
    if x==False or y==False or len(con)<6 or len(con)>12:
        print('\033[31mConta bancaria inválida\033[m')
        return 'invalida'
    else:
        return con

def confirm(msg):
    ctdr=0
    while True:
        try:
            c=str(input(msg)).upper().strip()[0]
        except:
            print('\033[31mOpção inválida, tente novamente.\033[m')
            ctdr=ctdr+1
        else:
            if c=='S' or c=='N':
                if c=='S':
                    return True
                else:
                    return False
            else:
                print('\033[31mOpção inválida, tente novamente.\033[m')
                ctdr=ctdr+1
        if ctdr==3:
            linha()
            print('\033[31mEncerrando por excesso de tentativa.\033[m')
            break
    return False

def pix(sal,pas):
    chave= key('Chave pix: ')
    while True:
        pix=valor('Valor do pix: ')
        s=saldo(sal,pix)
        if s==True:
            opção=True
            break
        else:
            opção =confirm('Tentar novamente? [S/N]: ')
            if opção == False:
                print('\033[33mOperação cancelada pelo usuário.\033[m')
                break
            else:
                print('\033[32mDigite um novo valor!\033[m')
    if opção==True:
        linha()
        pix1=str(f'{pix:.2f}')
        print(f'Pix no valor R${pix1.replace('.',',')}')
        print(f'Destinatario: {chave}')
        c=confirm('Concorda? [S/N]: ')
        linha()
        if c==True:
            p=password('Senha: ',pas)
            if p==True:
                print('\033[32mPix efetuado com sucesso\033[m')
                return pix
            else:
                print('\033[31mPix cancelado!\033[m')
                return 0
        else:
            print('\033[31mPix cancelado!\033[m')
            return 0
    else:
        return 0

def tranferencia(sal,pas):
    while True:
        con=conta('Conta: ')
        if con!= 'invalida':
            break
    while True:
        ag=agencia('Agencia: ')
        if ag!='invalida':
            break
    while True:
        tran=valor('Valor da transferencia: ')
        s=saldo(sal, tran)
        if s==True:
            opção=True
            break
        else:
            opção =confirm('Tentar novamente? [S/N]: ')
            if opção == False:
                print('\033[33mOperação cancelada pelo usuário.\033[m')
                break
            else:
                print('\033[32mDigite um novo valor!\033[m')
    if opção==True:
        linha()
        tran1=str(f'{tran:.2f}')
        print(f'Valor a ser transferido: R${tran1.replace('.',',')}')
        print(f'Destinatario: \n\033[33mConta:\033[m {con} \n\033[33mAgencia:\033[m {ag}')
        c=confirm('Concorda? [S/N]')
        linha()
        if c==True:
            p=password('Senha: ',pas)
            if p==True:
                print('\033[32mTransferencia efetuada com sucesso\033[m')
                return tran
            else:
                print('\033[31mTransferencia cancelada!\033[m')
                return 0
        else:
            print('\033[31mTransferencia cancelada!\033[m')
            return 0
    else:
        return 0

def saque(sal,pas):
    while True:
        saq=valor('Valor do saque: ')
        s=saldo(sal,saq)
        if s==True:
            opção=True
            break
        else:
            opção =confirm('Tentar novamente? [S/N]: ')
            if opção == False:
                print('\033[33mOperação cancelada pelo usuário.\033[m')
                break
            else:
                print('\033[32mDigite um novo valor!\033[m')
    if opção==True:
        linha()
        saq1=str(f'{saq:.2f}')
        print(f'Valor a ser sacado: {saq1.replace('.',',')}')
        c=confirm('Concorda? [S/N]: ')
        linha()
        if c==True:
            p=password('Senha: ',pas)
            if p==True:
                print('\033[32mSaque efetuado com sucesso\033[m')
                return saq
            else:
                print('\033[31mSaque cancelado!\033[m')
                return 0
        else:
            print('\033[31mSaque cancelado!\033[m')
            return 0
    else:
        return 0

def deposito(pas):
    dep=valor('Valor do depósito: ')
    linha()
    dep1=str(f'{dep:.2f}')
    print(f'Valor a ser depositado: R${dep1.replace('.',',')}')
    c=confirm('Concorda? [S/N]: ')
    linha()
    if c==True:
        p=password('Senha: ',pas)
        if p==True:
            print('\033[32mDepósito realizado com sucesso\033[m')
            return dep
        else:
            print('\033[31mDepósito cancelado!\033[m')
            return 0
    else:
        print('\033[31mDepósito cancelado!\033[m')
        return 0

def extrato(sal,tp,pf,tt,tf,ts,sf,dt,df):
    sal1=(f'{sal:.2f}')
    tp1=(f'{tp:.2f}')
    tt1=(f'{tt:.2f}')
    ts1=(f'{ts:.2f}')
    dt1=(f'{dt:.2f}')
    linha()
    print(f'Saldo atual: R${sal1.replace('.',',')}')
    linha()
    print('Pix'.ljust(24),end='')
    print(f'{pf:5}')
    print('Total:',end='')
    print(f'-R${tp1.replace('.',',')}'.rjust(23))
    linha()
    print('Transferencia'.ljust(24),end='')
    print(f'{tf:5}')
    print('Total:',end='')
    print(f'-R${tt1.replace('.',',')}'.rjust(23))
    linha()
    print('Saque'.ljust(24),end='')
    print(f'{sf:5}')
    print('Total:',end='')
    print(f'-R${ts1.replace('.',',')}'.rjust(23))
    linha()
    print('Depósito'.ljust(24),end='')
    print(f'{df:5}')
    print('Total:',end='')
    print(f'+R${dt1.replace('.',',')}'.rjust(23))
    linha()

def atualizar (user,sal,arq='User.txt'):
    a= open (arq, 'rt')
    b=a.readlines()
    a.close()
    for c in range (0,len(b)):
        linha=b[c].strip()
        if not linha:
            continue
        p=linha.split(';')
        if p[0]==user:
            nova=(f'{p[0]};{p[1]};{sal:.2f};\n')
            b[c]=nova
    d=open(arq, 'wt')
    d.writelines(b)
    d.close()

def vcpf(cpf):
    z=a=0
    if cpf==cpf[0]*11:
        return False
    else:
        for c in range (0,9):
            peso=10-c
            x=int(cpf[c])
            r=x*peso
            z+=r
        z=z%11
        if z<2:
            d=0
        else:
            d=11-z
        if d!=int(cpf[9]):
            return False
        else:
            for c in range (0,10):
                ps=11-c
                y=int(cpf[c])
                h=y*ps
                a+=h
            a=a%11
            if a<2:
                f=0
            else:
                f=11-a
            if f!=int(cpf[10]):
                return False
            else: 
                return True