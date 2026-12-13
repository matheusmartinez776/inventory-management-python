"""Inventory model adapted from the 2024 academic report."""
from dataclasses import dataclass
from datetime import date
from decimal import Decimal, InvalidOperation


@dataclass(frozen=True)
class Categoria:
    nome: str


@dataclass
class Produto:
    id_produto: int
    nome: str
    categoria: Categoria
    quantidade: int
    preco: Decimal
    localizacao: str

    def __post_init__(self):
        if type(self.quantidade) is not int or self.quantidade < 0:
            raise ValueError("Initial stock must be a non-negative integer")
        if type(self.id_produto) is not int or self.id_produto <= 0:
            raise ValueError("Invalid product ID")
        if not isinstance(self.categoria, Categoria) or not all(isinstance(v, str) and v.strip() for v in (self.nome, self.localizacao, self.categoria.nome)):
            raise ValueError("Invalid product details")
        try:
            self.preco = Decimal(str(self.preco))
        except InvalidOperation as exc:
            raise ValueError("Invalid price") from exc
        if not self.preco.is_finite() or self.preco < 0:
            raise ValueError("Invalid price")


@dataclass(frozen=True)
class Movimentacao:
    id_produto: int
    tipo_movimentacao: str
    quantidade: int
    data: date


class Estoque:
    def __init__(self):
        self.produtos = []
        self.movimentacoes = []

    def adicionar_produto(self, produto):
        if self.consultar_produto(produto.id_produto) is not None:
            raise ValueError("Duplicate product ID")
        self.produtos.append(produto)

    def consultar_produto(self, id_produto):
        return next((p for p in self.produtos if p.id_produto == id_produto), None)

    def consultar_movimentacoes(self, id_produto):
        return [m for m in self.movimentacoes if m.id_produto == id_produto]

    def _movimentar(self, id_produto, quantidade, tipo, data=None):
        if type(quantidade) is not int or quantidade <= 0:
            raise ValueError("Quantity must be a positive integer")
        produto = self.consultar_produto(id_produto)
        if produto is None:
            raise KeyError(id_produto)
        if tipo == "saida" and quantidade > produto.quantidade:
            raise ValueError("Insufficient stock")
        produto.quantidade += quantidade if tipo == "entrada" else -quantidade
        mov = Movimentacao(id_produto, tipo, quantidade, data or date.today())
        self.movimentacoes.append(mov)
        return mov

    def movimentar_entrada(self, id_produto, quantidade, data=None):
        return self._movimentar(id_produto, quantidade, "entrada", data)

    def movimentar_saida(self, id_produto, quantidade, data=None):
        return self._movimentar(id_produto, quantidade, "saida", data)

    def gerar_relatorio_estoque(self):
        return [
            {"id": p.id_produto, "name": p.nome, "category": p.categoria.nome,
             "quantity": p.quantidade, "location": p.localizacao,
             "unit_price": p.preco, "stock_value": p.preco * p.quantidade}
            for p in self.produtos
        ]
