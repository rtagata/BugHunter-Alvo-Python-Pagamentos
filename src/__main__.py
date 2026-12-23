"""Demonstração do alvo Python de pagamentos.

Monta duas contas fictícias, faz uma transferência e imprime os
saldos resultantes para conferência visual rápida.
"""

from pagamentos import Conta, ServicoTransferencia


def main():
    servico = ServicoTransferencia()
    servico.cadastrar(Conta("001", "Ana Ficticia", 1000.0))
    servico.cadastrar(Conta("002", "Bruno Ficticio", 500.0))
    servico.transferir("001", "002", 200.0, "chave-demo-1")
    print(f"Saldo Ana: {servico.buscar('001').saldo}")
    print(f"Saldo Bruno: {servico.buscar('002').saldo}")


if __name__ == "__main__":
    main()
