# Sistema Bancário Simples — Exercício POO

Projeto simples de sistema bancário desenvolvido em Python para praticar os quatro pilares da Programação Orientada a Objetos: Abstração, Herança, Encapsulamento e Polimorfismo, além do conceito de Agregação.

## Descrição do exercício

O sistema simula um banco (extremamente simplificado) onde clientes podem ter uma conta (corrente ou poupança) e realizar depósitos e saques. Contas correntes possuem um limite extra de saque em relação às contas poupança.

## Estrutura de classes

```
Conta (ABC)
 |-- ContaCorrente
 \-- ContaPoupanca

Pessoa (ABC)
 \-- Cliente --> Conta (agregacao)

Banco --> Cliente (agregacao)
```

### Conta (classe abstrata)
- Atributos: agencia, numero, saldo, id
- Metodo abstrato tentar_sacar(), implementado de forma diferente em cada subclasse (polimorfismo)
- Metodo concreto depositar()

### ContaCorrente e ContaPoupanca
- Herdam de Conta
- Cada uma define seu proprio limite de saque (_limite)
- Implementam tentar_sacar() validando saldo e limite antes de efetuar o saque

### Pessoa (classe abstrata)
- Atributos: nome, idade (acessados via @property)
- Metodo abstrato criar_conta()

### Cliente
- Herda de Pessoa
- Possui uma Conta (agregacao - o cliente tem uma conta, mas a conta existe de forma independente)
- Cria a conta correspondente ao seu tipo (corrente ou poupanca)

### Banco
- Agrega uma lista de Clientes
- Responsavel por autenticar o cliente antes de qualquer saque, verificando:
  - Se o cliente pertence ao banco
  - Se a agencia da conta e do banco
  - Se o numero da conta e valido para aquele banco
- So permite o saque (sacar()) se a autenticacao for bem-sucedida

## Como executar

```bash
python nome_do_arquivo.py
```

O programa solicitara que voce escolha o tipo de conta a ser criada:

```
Selecione qual conta voce deseja criar
1. ContaCorrente
2. ContaPoupanca
```

Em seguida, o script cria o cliente, gera a conta escolhida e realiza um saque de teste.

## Conceitos aplicados

| Conceito | Onde e aplicado |
|---|---|
| Abstracao | Classes Conta e Pessoa como ABC, com metodos abstratos |
| Heranca | ContaCorrente/ContaPoupanca herdam de Conta; Cliente herda de Pessoa |
| Polimorfismo | tentar_sacar() se comporta de forma diferente em cada tipo de conta |
| Encapsulamento | Atributo _limite protegido; acesso a nome/idade via @property |
| Agregacao | Cliente possui uma Conta; Banco possui uma lista de Clientes |

## Possiveis melhorias futuras

- Suporte a multiplos clientes e contas simultaneos via menu interativo
- Persistencia dos dados (arquivo ou banco de dados)
- Testes automatizados (unittest/pytest)
- Interface de linha de comando mais robusta para depositos e extratos

## Licenca

Projeto de estudo, livre para uso e modificacao.
