from datetime import date
from decimal import Decimal
from inventory import Categoria, Produto, Estoque


def main():
    estoque = Estoque()
    categoria = Categoria("Electronics")
    estoque.adicionar_produto(Produto(1, "Keyboard", categoria, 10, Decimal("80.00"), "A1"))
    estoque.movimentar_entrada(1, 5, date(2024, 10, 1))
    estoque.movimentar_saida(1, 3, date(2024, 10, 2))
    print("Inventory report:")
    for row in estoque.gerar_relatorio_estoque():
        print(row)
    print("Transaction history:")
    for mov in estoque.consultar_movimentacoes(1):
        print(mov)


if __name__ == "__main__":
    main()
