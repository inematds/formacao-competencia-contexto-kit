import unittest

from app import estoque, pedidos
from api import rotas


class TestPedidos(unittest.TestCase):
    def setUp(self):
        estoque.SALDO.update({"PAO-FERM": 40, "BOLO-CEN": 12, "CAFE-500": 25, "GELEIA-MOR": 8})

    def test_fecha_pedido_com_frete(self):
        r = pedidos.fechar([("PAO-FERM", 2, 18.0)], "sudeste")
        self.assertEqual(r, {"subtotal": 36.0, "frete": 15.0, "total": 51.0})

    def test_sem_estoque_devolve_o_que_reservou(self):
        with self.assertRaises(ValueError):
            pedidos.fechar([("PAO-FERM", 2, 18.0), ("GELEIA-MOR", 99, 20.0)], "sul")
        self.assertEqual(estoque.disponivel("PAO-FERM"), 40)

    def test_rota_recusa_pedido_vazio(self):
        self.assertEqual(rotas.post_pedido({"itens": []})[0], 400)

    def test_rota_cria_pedido(self):
        status, r = rotas.post_pedido({"itens": [{"sku": "CAFE-500", "qtd": 1, "preco": 32.0}], "regiao": "sul"})
        self.assertEqual((status, r["total"]), (201, 50.0))
