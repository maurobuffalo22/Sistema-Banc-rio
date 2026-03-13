from datetime import datetime
from abc import ABC, abstractmethod

class Cliente():

    def __init__(self, nome, cpf ):
        self.nome = nome
        self.cpf = cpf

    def __str__(self):
        return f"{self.nome} (CPF{self.cpf})"

class Agencia():

    def __init__(self, numero, nome = "Agência Padrão"):
        self.numero = numero
        self.nome = nome

    def __str__(self):
        return f"{self.numero} - {self.nome}"
    
class Transacao():
    def __init__(self, tipo, valor):
        self.tipo = tipo
        self.valor = valor
        self.data_hora = datetime.now()
    def __str__(self):
        data_fmt = self.data_hora.strftime("%d/%m/%Y %H:%M:%S")
        return f"[{data_fmt}] {self.tipo}: R$ {self.valor:.2f}"

class Conta(ABC):
    proximo_numero = 1

    def __init__(self, cliente, agencia):
        self.numero = Conta.proximo_numero
        Conta.proximo_numero += 1
        self.cliente = cliente
        self.agencia = agencia
        self.saldo = 0.0
        self.transacoes = []

    @abstractmethod
    def sacar(self, valor):
        pass

    def depositar(self, valor):
        if valor <= 0:
            print("Valor de depósito inválido.")
            return
        self.saldo += valor
        self.transacoes.append(Transacao("DEPÓSITO", valor))
        print(f"Depósito realizado. Saldo atual: R$ {self.saldo:.2f}")

    def extrato(self):
        print("=" * 40)
        print(f"EXTRATO - Conta {self.numero}")
        print(f"Cliente: {self.cliente}")
        print(f"Agência: {self.agencia}")
        print(f"Saldo atual: R$ {self.saldo:.2f}")
        print("=" * 40)

    def historico_transacoes(self):
        print("=" * 40)
        print(f"HISTÓRICO - Conta {self.numero}")
        if not self.transacoes:
            print("Nenhuma transação encontrada.")
        else:
            for t in self.transacoes:
                print(t)
        print("=" * 40)


class ContaCorrente(Conta):
    def __init__(self, cliente, agencia, limite=500):
        super().__init__(cliente, agencia)
        self.limite = limite

    def sacar(self, valor):
        if valor <= 0:
            print("Valor de saque inválido.")
            return
        if self.saldo + self.limite < valor:
            print("Saldo insuficiente (considerando limite).")
            return
        self.saldo -= valor
        self.transacoes.append(Transacao("SAQUE CC", valor))
        print(f"Saque realizado. Saldo atual: R$ {self.saldo:.2f}")


class ContaPoupanca(Conta):
    def __init__(self, cliente, agencia, rendimento=0.01):
        super().__init__(cliente, agencia)
        self.rendimento = rendimento

    def sacar(self, valor):
        if valor <= 0:
            print("Valor de saque inválido.")
            return
        if self.saldo < valor:
            print("Saldo insuficiente na poupança.")
            return
        self.saldo -= valor
        self.transacoes.append(Transacao("SAQUE CP", valor))
        print(f"Saque realizado. Saldo atual: R$ {self.saldo:.2f}")

    def aplicar_rendimento(self):
        ganho = self.saldo * self.rendimento
        self.saldo += ganho
        self.transacoes.append(Transacao("RENDIMENTO", ganho))
        print(f"Rendimento aplicado. Saldo atual: R$ {self.saldo:.2f}")


class Banco:
    def __init__(self, nome="Banco Python"):
        self.nome = nome
        self.agencias = []
        self.clientes = []
        self.contas = []

    def criar_agencia_padrao(self):
        if not self.agencias:
            self.agencias.append(Agencia(1, "Agência Central"))

    def adicionar_agencia(self, numero, nome):
        agencia = Agencia(numero, nome)
        self.agencias.append(agencia)
        return agencia

    def encontrar_agencia(self, numero):
        for ag in self.agencias:
            if ag.numero == numero:
                return ag
        return None

    def criar_cliente(self, nome, cpf):
        cliente = Cliente(nome, cpf)
        self.clientes.append(cliente)
        return cliente

    def encontrar_conta(self, numero_conta):
        for conta in self.contas:
            if conta.numero == numero_conta:
                return conta
        return None

    def criar_conta(self, tipo_conta, cliente, agencia):
        if tipo_conta == 1:
            conta = ContaCorrente(cliente, agencia)
        elif tipo_conta == 2:
            conta = ContaPoupanca(cliente, agencia)
        else:
            print("Tipo de conta inválido.")
            return None
        self.contas.append(conta)
        print(f"Conta criada com sucesso! Número: {conta.numero}")
        return conta


def menu():
    banco = Banco()
    banco.criar_agencia_padrao()

    while True:
        print("\n===== SISTEMA BANCÁRIO PYTHON =====")
        print("1 - Criar novo cliente")
        print("2 - Criar nova conta")
        print("3 - Depositar")
        print("4 - Sacar")
        print("5 - Extrato")
        print("6 - Histórico de transações")
        print("7 - Aplicar rendimento (poupança)")
        print("0 - Sair")

        opc = input("Escolha uma opção: ")

        if opc == "1":
            nome = input("Nome do cliente: ")
            cpf = input("CPF do cliente: ")
            cliente = banco.criar_cliente(nome, cpf)
            print(f"Cliente criado: {cliente}")

        elif opc == "2":
            if not banco.clientes:
                print("Nenhum cliente cadastrado. Crie um cliente primeiro.")
                continue

            print("Clientes disponíveis:")
            for i, c in enumerate(banco.clientes, start=1):
                print(f"{i} - {c}")

            idx = int(input("Escolha o número do cliente: ")) - 1
            if idx < 0 or idx >= len(banco.clientes):
                print("Cliente inválido.")
                continue

            cliente = banco.clientes[idx]
            print("Tipos de conta:")
            print("1 - Conta Corrente")
            print("2 - Conta Poupança")
            tipo = int(input("Escolha o tipo de conta: "))

            agencia = banco.agencias[0]  # simples: sempre a agência padrão
            banco.criar_conta(tipo, cliente, agencia)

        elif opc == "3":
            num = int(input("Número da conta: "))
            conta = banco.encontrar_conta(num)
            if not conta:
                print("Conta não encontrada.")
                continue
            valor = float(input("Valor do depósito: "))
            conta.depositar(valor)

        elif opc == "4":
            num = int(input("Número da conta: "))
            conta = banco.encontrar_conta(num)
            if not conta:
                print("Conta não encontrada.")
                continue
            valor = float(input("Valor do saque: "))
            conta.sacar(valor)

        elif opc == "5":
            num = int(input("Número da conta: "))
            conta = banco.encontrar_conta(num)
            if not conta:
                print("Conta não encontrada.")
                continue
            conta.extrato()

        elif opc == "6":
            num = int(input("Número da conta: "))
            conta = banco.encontrar_conta(num)
            if not conta:
                print("Conta não encontrada.")
                continue
            conta.historico_transacoes()

        elif opc == "7":
            num = int(input("Número da conta (poupança): "))
            conta = banco.encontrar_conta(num)
            if not conta:
                print("Conta não encontrada.")
                continue
            if isinstance(conta, ContaPoupanca):
                conta.aplicar_rendimento()
            else:
                print("Essa conta não é poupança.")

        elif opc == "0":
            print("Saindo do sistema...")
            break

        else:
            print("Opção inválida. Tente novamente.")


if __name__ == "__main__":
    menu()

