# NexBank V2

Sistema bancário simulado via terminal, desenvolvido em Python como projeto de estudo e portfólio.

A V2 é uma reconstrução do NexBank: o código foi reorganizado em funções separadas por responsabilidade, com cadastro de usuários, login e persistência dos dados em arquivo de texto.

## Funcionalidades

- Cadastro de usuário com CPF e senha numérica de 4 a 6 dígitos
- Validação de CPF com dígito verificador
- Impedimento de cadastro com CPF duplicado
- Login com limite de 3 tentativas de senha
- Saldo inicial de R$ 2.000,00 ao criar a conta
- Pix com chave CPF, telefone ou e-mail validada
- Transferência com validação de agência e conta
- Saque e depósito
- Confirmação e senha antes de concluir cada operação
- Tratamento de valores em dinheiro (aceita vírgula ou ponto, recusa valores inválidos)
- Extrato resumido com quantidade e total por tipo de operação
- Saldo salvo em arquivo: ao fechar e reabrir o programa, o saldo continua o mesmo

## Como executar

1. Clone o repositório:

```bash
git clone https://github.com/WRF-Dev/NexBank.git
```

2. Acesse a pasta da V2:

```bash
cd NexBank/V2
```

3. Execute o arquivo principal:

```bash
python3 NexBank.py
```

Na primeira execução, cadastre um usuário pelo menu. Os dados ficam salvos localmente no arquivo `User.txt`, criado automaticamente na pasta `V2`.

## Estrutura do projeto

```
V2/
├── NexBank.py        # arquivo principal, menu de operações
└── LibNB/
    ├── Interface.py  # menu de entrada e login
    ├── cadastro.py   # cadastro de usuários
    └── lib.py        # validações e operações (Pix, transferência, saque, depósito)
```

## Observações

- Projeto de estudo: nenhuma transação financeira real é realizada.
- Os dados são salvos em um arquivo de texto local (`User.txt`), sem banco de dados.
- A senha é guardada em texto puro porque criptografia ainda não faz parte do escopo desta versão — o projeto acompanha minha evolução como programador, e cada versão usa apenas conceitos que já estudei.
