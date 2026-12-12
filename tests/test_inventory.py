import unittest
from decimal import Decimal
from inventory import Categoria, Produto, Estoque


class InventoryTests(unittest.TestCase):
    def setUp(self):
        self.stock = Estoque()
        self.product = Produto(1, "Keyboard", Categoria("Electronics"), 10, Decimal("80"), "A1")
        self.stock.adicionar_produto(self.product)

    def test_lookup(self):
        self.assertIs(self.stock.consultar_produto(1), self.product)
        self.assertIsNone(self.stock.consultar_produto(2))

    def test_duplicate(self):
        with self.assertRaises(ValueError):
            self.stock.adicionar_produto(self.product)

    def test_movements(self):
        self.stock.movimentar_entrada(1, 5)
        self.stock.movimentar_saida(1, 3)
        self.assertEqual(self.product.quantidade, 12)
        self.assertEqual([m.tipo_movimentacao for m in self.stock.consultar_movimentacoes(1)], ["entrada", "saida"])

    def test_insufficient_stock(self):
        with self.assertRaises(ValueError):
            self.stock.movimentar_saida(1, 11)
        self.assertEqual(self.product.quantidade, 10)
        self.assertEqual(self.stock.consultar_movimentacoes(1), [])

    def test_invalid_quantity(self):
        for quantity in (0, -1, 1.5, True):
            with self.subTest(quantity=quantity):
                with self.assertRaises(ValueError):
                    self.stock.movimentar_entrada(1, quantity)

    def test_missing_product(self):
        with self.assertRaises(KeyError):
            self.stock.movimentar_saida(99, 1)

    def test_report(self):
        self.assertEqual(self.stock.gerar_relatorio_estoque()[0]["stock_value"], Decimal("800"))

    def test_invalid_initial_stock(self):
        with self.assertRaises(ValueError):
            Produto(2, "Mouse", Categoria("Electronics"), -1, Decimal("10"), "A2")


if __name__ == "__main__":
    unittest.main()
