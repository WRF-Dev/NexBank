from LibNB.Interface import inicial
from LibNB import lib
from time import sleep

pf=tp=tt=tf=sf=st=df=dt=0
r=inicial()
if r!=False:
    sal=r[2]
    while True:
        sal1=(f'{sal:.2f}')
        lib.meni()
        lib.linha()
        print(f'\033[34m{'PAGINA INICIAL':^30}\033[m')
        lib.linha()
        print(f'{'Saldo: R$':>15}{sal1.replace('.',','):<15}')
        lib.linha()
        print('[1] Extrato')
        print('[2] Pix')
        print('[3] Transferencia')
        print('[4] Saque')
        print('[5] Deposito')
        print('[6] Sair')
        print(' ')
        o=lib.lint2('Opção: ')
        lib.linha()
        sleep(0.5)
        if o==1:
            lib.extrato(sal,tp,pf,tt,tf,st,sf,dt,df)
            sleep(4)
        elif o==2:
            vp=lib.pix(sal,r[1])
            if vp>0:
                sal-=vp
                pf+=1
                tp+=vp
                lib.atualizar(r[0],sal)
                sleep(0.5)
        elif o==3:
            vt=lib.tranferencia(sal,r[1])
            if vt>0:
                sal-=vt
                tf+=1
                tt+=vt
                lib.atualizar(r[0],sal)
                sleep(0.5)
        elif o==4:
            vs=lib.saque(sal,r[1])
            if vs>0:
                sal-=vs
                sf+=1
                st+=vs
                lib.atualizar(r[0],sal)
                sleep(0.5)
        elif o==5:
            vd=lib.deposito(r[1])
            if vd>0:
                sal+=vd
                df+=1
                dt+=vd
                lib.atualizar(r[0],sal)
                sleep(0.5)
        elif o==6:
            print(f'\033[31m{'Saindo...':^30}\033[m')
            sleep(1)
            break
    lib.linha()
    print(f'\033[34m{'NexBank agradece seu apoio!':^30}\033[m')
    lib.linha()