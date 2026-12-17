from time import sleep
user='ADM'
pas=123456
sal=2000
pf=tf=tp=inc=df=tt=td=ts=tsa=0
print('='*40)
print(f'\033[34m{'NEXBANK':^40}')
print(f'{'smart financial technology':^40}')
print('\033[m='*40)
while True:
    u=str(input('User: '))
    p=int(input('Password: '))
    print('='*40)
    if u==user and p==pas:
        break
    else:
        if p!=pas and u!=user:
            print('\033[31mUsuario e Senha inválidos\033[m')
            inc+=1
        elif p!=pas:
            print('\033[31mSenha inválida\033[m')
            inc+=1
            sleep(1)
        elif u!=user:
            print('\033[31mUsuario inválido\033[m')
            inc+=1
            sleep(1)
    if inc==3:
        print('='*40)
        print('\033[31mSessão encerrada por excesso de tentativas\033[m')
        sleep(2)
        break
    print('='*40)
while True:
    if inc==3:
        break
    print(f'\033[34m{'NEXBANK':^40}')
    print(f'{'smart financial technology':^40}\033[m')
    print('='*40)
    print(f'\033[32mSaldo R${sal:.2f}\033[m'.center(50))
    print('='*40)
    print(f'{'MENU':^40}')
    print('='*40)
    print('[1] Extrato')
    print('[2] Pix')
    print('[3] Transferencia')
    print('[4] Saque')
    print('[5] Deposito')
    print('[6] Sair')
    print(' ')
    o=int(input('Opção: '))
    print('='*40)
    if o==1:
        print(f'Saldo atual: {sal}')
        print('='*40)
        print('Pix'.ljust(39),end='')
        print(f'{pf}')
        print('Total:',end='')
        print(f'-R${tp}'.rjust(31))
        print('='*40)
        print('Transferencia'.ljust(39),end='')
        print(f'{tf}')
        print('Total:',end='')
        print(f'-R${tt}'.rjust(31))
        print('='*40)
        print('Saque'.ljust(39), end= '')
        print(f'{ts}')
        print('Total:',end='')
        print(f'-R${tsa}'.rjust(31))
        print('='*40)
        print('Depositos'.ljust(39),end='')
        print(f'{df}')
        print('Total:',end='')
        print(f'+R${td}'.rjust(31))
        print('='*40)
        sleep(4)
    elif o==2:
        pix=float(input('Valor do pix: '))
        chave=int(input('Chave pix: '))
        p=int(input('Senha: '))
        if p==pas and sal>=pix and pix>0:
            sal-=pix
            pf+=1
            tp+=pix
            print('\033[32mPix efetuado com sucesso\033[m')
        else:
            if sal<pix:
                print('\033[31mSaldo insuficiente\033[m')
            if p!=pas:
                print('\033[31mSenha inválida\033[m')
            if pix<=0:
                print('\033[31mValor inválido\033[m')
        sleep(2)
    elif o==3:
        con=int(input('Conta: '))
        ag=int(input('Agencia: '))
        tran=float(input('Valor da transferencia: '))
        p=int(input('Senha: '))
        if p==pas and sal>=tran and tran>0:
            sal-=tran
            tf+=1
            tt+=tran
            print('\033[32mTransferencia efetuada com sucesso\033[m')
        else:
            if sal <tran:
                print('\033[31mSaldo insuficiente\033[m')
            if p!=pas:
                print('\033[31mSenha inválida\033[m')
            if tran<=0:
                print('\033[31mValor inválido\033[m')
        sleep(2)
    elif o==4:
        saq=(float(input('Valor do saque: ')))
        p=int(input('Senha: '))
        if p==pas and saq<=sal and saq>0:
            sal-=saq
            ts+=1
            tsa+=saq
            print('\033[32mSaque efetuado com sucesso\033[m')
        else:
            if sal<saq:
                print('\033[31mSaldo insuficiente\033[m')
            if p!=pas:
                print('\033[31mSenha inválida\033[m')
            if saq<=0:
                print('\033[31mValor inválido\033[m')
        sleep(2)
    elif o==5:
        dep=float(input('Valor do depósito: '))
        p=int(input('Senha: '))
        if p==pas and dep >0:
            sal+=dep
            df+=1
            td+=dep
            print('\033[32mDepósito realizado com sucesso\033[m')
        else:
            if dep<=0:
                print('\033[31mValor inválido\033[m')
            if p!=pas:
                print('\033[31mSenha inválida\033[m')
        sleep(2)
    elif o==6:
        print('Saindo...')
        sleep(2)
        break
    else:
        print('\033[31mOpção inválida.')
        sleep(3)
print('='*40)
print('\033[34mNexBank agradece seu apoio!\033[m'.center(50))
print('='*40)
