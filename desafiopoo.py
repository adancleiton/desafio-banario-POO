from __future__ import annotations
from abc import ABC, abstractmethod
from datetime import datetime


class PessoaFisica:
    """Classe que contém os dados pessoais de uma pessoa física."""
    def __init__(self, cpf: str, nome: str, data_nascimento: str):
        self.cpf = cpf
        self.nome = nome
        self.data_nascimento = data_nascimento


class Cliente(PessoaFisica):
    """
    Classe que representa o cliente. Herda de PessoaFisica.
    Um cliente pode ter múltiplas contas.
    """
    def __init__(self, cpf: str, nome: str, data_nascimento: str, endereco: str):
        super().__init__(cpf, nome, data_nascimento)
        self.endereco = endereco
        self.contas: list[Conta] = []

    def adicionar_conta(self, conta: Conta):
        """Adiciona uma conta à lista de contas do cliente."""
        self.contas.append(conta)

    def realizar_transacao(self, conta: Conta, transacao: Transacao):
        """Realiza uma transação em uma das contas do cliente."""
        transacao.registrar(conta)


class Conta:
    """
    Classe que representa a conta bancária. Cada conta está associada a um cliente
    e possui um histórico de transações.
    """
    def __init__(self, numero: int, cliente: Cliente):
        self._saldo = 0.0
        self._numero = numero
        self._agencia = "0001"
        self._cliente = cliente
        self._historico = Historico()

    @property
    def saldo(self) -> float:
        """Retorna o saldo da conta."""
        return self._saldo

    @property
    def numero(self) -> int:
        return self._numero
        
    @property
    def agencia(self) -> str:
        return self._agencia

    @property
    def cliente(self) -> Cliente:
        return self._cliente

    @property
    def historico(self) -> Historico:
        return self._historico

    @classmethod
    def nova_conta(cls, cliente: Cliente, numero: int) -> Conta:
        """Método de fábrica para criar uma nova conta."""
        return cls(numero, cliente)

    def sacar(self, valor: float) -> bool:
        """Realiza um saque na conta se houver saldo."""
        if valor > self.saldo:
            print("\n@@@ Operação falhou! Saldo insuficiente. @@@")
        elif valor > 0:
            self._saldo -= valor
            print("\n=== Saque realizado com sucesso! ===")
            return True
        else:
            print("\n@@@ Operação falhou! O valor informado é inválido. @@@")
        return False

    def depositar(self, valor: float) -> bool:
        """Realiza um depósito na conta."""
        if valor > 0:
            self._saldo += valor
            print("\n=== Depósito realizado com sucesso! ===")
            return True
        else:
            print("\n@@@ Operação falhou! O valor informado é inválido. @@@")
            return False


class ContaCorrente(Conta):
    """
    Classe para contas correntes, que herda de Conta e adiciona
    regras de limite por saque e número de saques.
    """
    def __init__(self, numero: int, cliente: Cliente, limite: float = 500.0, limite_saques: int = 3):
        super().__init__(numero, cliente)
        self._limite = limite
        self._limite_saques = limite_saques

    def sacar(self, valor: float) -> bool:
        """Sobrescreve o método sacar para incluir validações de limite e quantidade."""
        saques_realizados = [
            transacao for transacao in self.historico.transacoes if isinstance(transacao, Saque)
        ]
        
        if valor > self._limite:
            print(f"\n@@@ Operação falhou! O valor do saque excede o limite de R$ {self._limite:.2f}. @@@")
        elif len(saques_realizados) >= self._limite_saques:
            print(f"\n@@@ Operação falhou! Número máximo de {self._limite_saques} saques excedido. @@@")
        else:
            # Se passar nas validações, chama o método sacar da classe mãe
            return super().sacar(valor)
        
        return False

    def __str__(self) -> str:
        return f"Agência: {self.agencia}\tC/C: {self.numero}\tTitular: {self.cliente.nome}"


class Historico:
    """Gerencia o histórico armazenando os objetos de transação."""
    def __init__(self):
        self._transacoes: list[Transacao] = []

    @property
    def transacoes(self) -> list[Transacao]:
        return self._transacoes

    def adicionar_transacao(self, transacao: Transacao):
        """Adiciona um objeto de transação à lista."""
        self._transacoes.append(transacao)


class Transacao(ABC):
    """Interface para as transações."""
    @property
    @abstractmethod
    def valor(self) -> float:
        pass

    @abstractmethod
    def registrar(self, conta: Conta):
        pass


class Saque(Transacao):
    """Classe para a transação de saque."""
    def __init__(self, valor: float):
        self._valor = valor

    @property
    def valor(self) -> float:
        return self._valor

    def registrar(self, conta: Conta):
        if conta.sacar(self.valor):
            conta.historico.adicionar_transacao(self)


class Deposito(Transacao):
    """Classe para a transação de depósito."""
    def __init__(self, valor: float):
        self._valor = valor

    @property
    def valor(self) -> float:
        return self._valor

    def registrar(self, conta: Conta):
        if conta.depositar(self.valor):
            conta.historico.adicionar_transacao(self)


# --- ATUALIZAÇÃO DAS FUNÇÕES DO MENU PARA USAR OS OBJETOS ---
# (Esta parte de interação com o usuário permanece a mesma, pois já estava
# projetada para chamar a lógica que agora está encapsulada nos objetos)

def menu():
    menu_texto = """
    ================ MENU ================
    [d]\tDepositar
    [s]\tSacar
    [e]\tExtrato
    [nc]\tNova conta
    [lc]\tListar contas
    [nu]\tNovo usuário
    [q]\tSair
    => """
    return input(menu_texto).lower()

def filtrar_cliente(cpf: str, clientes: list[Cliente]) -> Cliente | None:
    clientes_filtrados = [c for c in clientes if c.cpf == cpf]
    return clientes_filtrados[0] if clientes_filtrados else None

def recuperar_conta_do_cliente(cliente: Cliente) -> Conta | None:
    if not cliente.contas:
        print("\n@@@ Cliente não possui conta! @@@")
        return None
    # Simplificação: retorna a primeira conta do cliente.
    return cliente.contas[0]

def depositar(clientes: list[Cliente]):
    cpf = input("Informe o CPF do cliente: ")
    cliente = filtrar_cliente(cpf, clientes)
    if not cliente:
        print("\n@@@ Cliente não encontrado! @@@")
        return

    try:
        valor = float(input("Informe o valor do depósito: "))
        transacao = Deposito(valor)
        conta = recuperar_conta_do_cliente(cliente)
        if conta:
            cliente.realizar_transacao(conta, transacao)
    except ValueError:
        print("\n@@@ Valor inválido! Por favor, informe um número. @@@")


def sacar(clientes: list[Cliente]):
    cpf = input("Informe o CPF do cliente: ")
    cliente = filtrar_cliente(cpf, clientes)
    if not cliente:
        print("\n@@@ Cliente não encontrado! @@@")
        return

    try:
        valor = float(input("Informe o valor do saque: "))
        transacao = Saque(valor)
        conta = recuperar_conta_do_cliente(cliente)
        if conta:
            cliente.realizar_transacao(conta, transacao)
    except ValueError:
        print("\n@@@ Valor inválido! Por favor, informe um número. @@@")

def exibir_extrato(clientes: list[Cliente]):
    cpf = input("Informe o CPF do cliente: ")
    cliente = filtrar_cliente(cpf, clientes)
    if not cliente:
        print("\n@@@ Cliente não encontrado! @@@")
        return

    conta = recuperar_conta_do_cliente(cliente)
    if conta:
        print("\n================ EXTRATO ================")
        transacoes = conta.historico.transacoes
        if not transacoes:
            print("Não foram realizadas movimentações.")
        else:
            for transacao in transacoes:
                tipo = transacao.__class__.__name__
                valor = transacao.valor
                print(f"{tipo}:\t\tR$ {valor:.2f}")
        print(f"\nSaldo:\t\tR$ {conta.saldo:.2f}")
        print("==========================================")

def criar_cliente(clientes: list[Cliente]):
    cpf = input("Informe o CPF (somente número): ")
    if filtrar_cliente(cpf, clientes):
        print("\n@@@ Já existe cliente com esse CPF! @@@")
        return

    nome = input("Informe o nome completo: ")
    data_nascimento = input("Informe a data de nascimento (dd-mm-aaaa): ")
    endereco = input("Informe o endereço (logradouro, nro - bairro - cidade/UF): ")

    novo_cliente = Cliente(cpf=cpf, nome=nome, data_nascimento=data_nascimento, endereco=endereco)
    clientes.append(novo_cliente)
    print("\n=== Cliente criado com sucesso! ===")

def criar_conta(numero_conta: int, clientes: list[Cliente], contas: list[Conta]):
    cpf = input("Informe o CPF do cliente: ")
    cliente = filtrar_cliente(cpf, clientes)
    if not cliente:
        print("\n@@@ Cliente não encontrado! @@@")
        return

    nova_conta = ContaCorrente.nova_conta(cliente=cliente, numero=numero_conta)
    contas.append(nova_conta)
    cliente.adicionar_conta(nova_conta)
    print("\n=== Conta criada com sucesso! ===")

def listar_contas(contas: list[Conta]):
    if not contas:
        print("\nNenhuma conta cadastrada.")
    for conta in contas:
        print("=" * 40)
        print(str(conta))

def main():
    clientes: list[Cliente] = []
    contas: list[Conta] = []
    while True:
        opcao = menu()
        if opcao == 'd':
            depositar(clientes)
        elif opcao == 's':
            sacar(clientes)
        elif opcao == 'e':
            exibir_extrato(clientes)
        elif opcao == 'nu':
            criar_cliente(clientes)
        elif opcao == 'nc':
            numero_conta = len(contas) + 1
            criar_conta(numero_conta, clientes, contas)
        elif opcao == 'lc':
            listar_contas(contas)
        elif opcao == 'q':
            break
        else:
            print("\n@@@ Operação inválida, por favor selecione novamente a operação desejada. @@@")

if __name__ == "__main__":
    main()