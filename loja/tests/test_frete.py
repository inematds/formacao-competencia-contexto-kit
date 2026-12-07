import unittest

from app import frete


class TestFrete(unittest.TestCase):
    def test_abaixo_de_150_paga_frete(self):
        self.assertEqual(frete.calcular(149.99, "sul"), 18.0)

    def test_acima_de_150_frete_gratis(self):
        self.assertEqual(frete.calcular(200.0, "norte"), 0.0)

    def test_exatamente_150_frete_gratis(self):
        self.assertEqual(frete.calcular(150.0, "nordeste"), 0.0)

    def test_regiao_desconhecida(self):
        with self.assertRaises(ValueError):
            frete.calcular(50.0, "lua")
