"""Testes do caminho feliz do alvo Python de pagamentos.

Conferem transferência válida e taxa básica. Casos de borda ficam
fora de propósito, para não entregar o gabarito dos problemas
plantados neste projeto-alvo.
"""

import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from pagamentos import Conta, ServicoTransferencia


class TestPagamentos(unittest.TestCase):
    """Agrupa os testes básicos de transferência entre contas."""

    def setUp(self):
        self.servico = ServicoTransferencia()
        self.servico.cadastrar(Conta("001", "Ana Ficticia", 1000.0))
        self.servico.cadastrar(Conta("002", "Bruno Ficticio", 500.0))

    def test_transferencia_valida(self):
        self.assertTrue(self.servico.transferir("001", "002", 200.0, "chave-1"))
        self.assertEqual(self.servico.buscar("001").saldo, 800.0)
        self.assertEqual(self.servico.buscar("002").saldo, 700.0)

    def test_taxa_basica(self):
        self.assertEqual(self.servico.calcular_taxa(200.0), 1.0)


if __name__ == "__main__":
    unittest.main()
