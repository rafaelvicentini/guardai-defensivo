import sqlite3
import unittest
from app import buscar_cliente, criar_demo

class TestConsulta(unittest.TestCase):
    def setUp(self):
        self.conexao = sqlite3.connect(":memory:")
        self.addCleanup(self.conexao.close)
        criar_demo(self.conexao)

    def test_encontra_cliente(self):
        self.assertEqual(buscar_cliente(self.conexao, "Rafael Demo"), "Rafael Demo")

    def test_cliente_inexistente(self):
        self.assertIsNone(buscar_cliente(self.conexao, "Estela Demo"))

    def test_nome_com_apostrofo(self):
        self.assertEqual(buscar_cliente(self.conexao, "D'Ávila"), "D'Ávila")

    def test_busca_exata_sem_usar_curinga(self):
        self.assertIsNone(buscar_cliente(self.conexao, "%"))

if __name__ == "__main__":
    unittest.main()
