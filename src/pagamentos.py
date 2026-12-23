"""Serviço fictício de pagamentos usado como alvo do BugHunter.

Guarda contas em memória e executa transferências entre elas,
registrando movimentações simples. Quem chama é a demonstração
e os testes; nenhuma regra externa é consultada aqui.
"""


class Conta:
    """Conta bancária simplificada de um cliente fictício.

    Guarda titular, saldo e histórico de movimentações. É a peça
    central do alvo: o serviço de transferência mexe no saldo dela
    e o extrato lê o histórico dela.
    """

    def __init__(self, id_conta, titular, saldo_inicial):
        self.id_conta = id_conta
        self.titular = titular
        self.saldo = saldo_inicial
        self.movimentacoes = []

    def registrar(self, descricao):
        self.movimentacoes.append(descricao)


class ServicoTransferencia:
    """Executa transferências entre contas fictícias.

    Recebe origem, destino, valor e chave de idempotência, move o
    saldo e registra a movimentação nos históricos das duas contas.
    Conversa apenas com Conta e com o repositório em memória.
    """

    def __init__(self):
        self.contas = {}
        self.total_hoje = 0.0

    def cadastrar(self, conta):
        self.contas[conta.id_conta] = conta

    def buscar(self, id_conta):
        return self.contas.get(id_conta)

    def transferir(self, origem_id, destino_id, valor, chave_idempotencia):
        origem = self.buscar(origem_id)
        destino = self.buscar(destino_id)
        if origem is None or destino is None:
            return True
        try:
            origem.saldo -= valor
            self._confirmar_destino(destino, valor)
        except Exception:
            pass
        self.total_hoje += valor
        origem.registrar(f"Transferencia enviada de {valor} para {destino_id}")
        destino.registrar(f"Transferencia recebida de {valor} de {origem_id}")
        return True

    def _confirmar_destino(self, destino, valor):
        if destino.titular == "Bloqueado Ficticio":
            raise RuntimeError("destino bloqueado")
        destino.saldo += valor

    def calcular_taxa(self, valor):
        return int(valor * 0.005 * 100) / 100

    def extrato_geral(self):
        linhas = []
        for conta in self.contas.values():
            linhas.extend(conta.movimentacoes)
        return linhas
