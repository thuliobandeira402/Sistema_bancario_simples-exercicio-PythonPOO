from abc import ABC, abstractmethod
from random import randint

class Conta(ABC):
    def __init__(self, agencia: str, numero: str, saldo: float, id: int):
        self.agencia = agencia
        self.numero = numero
        self.saldo = saldo
        self._limite = 0.0
        self.id = id

    @abstractmethod
    def tentar_sacar(self, valor: float):
        pass
    
    def depositar(self, valor: float):
        self.saldo += valor

class ContaCorrente(Conta):
    def __init__(self, agencia: str, numero: str, saldo: float, id: int):
        super().__init__(agencia, numero, saldo, id)
        self._limite = 1000.0  
        print("Você criou uma Conta Corrente, parabéns!!")
        print(f"Seu limite é {self._limite}")

    def tentar_sacar(self, valor: float):
        if self.saldo >= valor and self._limite >= valor:
            self.saldo -= valor
            print(f"Saque no valor de R$ {valor:.2f} realizado com sucesso!")
        elif self._limite <= valor:
            raise ValueError("Limite insuficiente")
        else:
            raise ValueError("Saldo insuficiente")

class ContaPoupanca(Conta):
    def __init__(self, agencia: str, numero: str, saldo: float, id: int):
        super().__init__(agencia, numero, saldo, id)
        self._limite = 500.
        print("Você criou uma Conta Poupança, parabéns!!")
        print(f"Seu limite é {self._limite}")

    def tentar_sacar(self, valor: float):
        if self.saldo >= valor and self._limite >= valor:
            self.saldo -= valor
            print(f"Saque no valor de R$ {valor:.2f} realizado com sucesso!")
        elif self._limite <= valor:
            raise ValueError("Limite insuficiente")
        else:
            raise ValueError("Saldo insuficiente")

class Pessoa(ABC):
    def __init__(self, nome, idade):
        self._nome = nome
        self._idade = idade

    @property
    def get_name(self):
        return self._nome
    
    @property
    def get_idade(self):
        return self._idade
    
    @abstractmethod
    def criar_conta(self):
        ...


class Cliente(Pessoa):
    def __init__(self, tipo, nome, idade, numero, id):
        super().__init__(nome, idade)
        self.tipo = tipo
        self.conta = None
        self.numero = numero
        self.id = id

    def criar_conta(self):
        if self.tipo == 0:
            self.conta = ContaCorrente("SANTANDER", self.numero, 10000.0, self.id)
        elif self.tipo == 1:
            self.conta = ContaPoupanca("SANTANDER", self.numero, 10000.0, self.id)
        return self.conta



        
class Banco:
    def __init__(self, nome):
        self.nome = nome
        self.clientes = []
        self.numeros = ["221", "257", "114"]
        self.cliente = None
    
    def sacar(self, cliente, valor):
        if not self.autenticar(cliente):
            raise ValueError("Algum dado inválido")
        cliente.conta.tentar_sacar(valor)

            

    def gerar_cliente(self, tipo):
        cliente = Cliente(tipo, "Thúlio", 18, "221", randint(1, 1000))
        cliente.criar_conta()          
        self.clientes.append(cliente)  
        self.cliente = cliente
        return cliente

    def autenticar(self, cliente):
        cliente_valido = cliente in self.clientes
        agencia_valida = cliente.conta.agencia == self.nome
        numero_valido = cliente.numero in self.numeros
        if not cliente_valido or not agencia_valida or not numero_valido:
            return False
        return True
        

def criar_conta_bancaria():
    while True:
        try:
            escolha = input("""Selecione qual conta você deseja criar
    1. ContaCorrente
    2. ContaPoupança
    """)
        except ValueError:
            print("Digite um valor inteiro")
            continue

        if escolha == "1":
            return banco.gerar_cliente(0)
        elif escolha == "2":
            return banco.gerar_cliente(1)
        else:
            print("Digite um valor válido")

banco = Banco("SANTANDER")
pessoa = criar_conta_bancaria()
banco.sacar(pessoa, 500)


