class Calculator:
    def add(self, a: float, b: float) -> float:
        """Metodo ja implementado para servir de exemplo."""
        return a + b

    def subtract(self, a: float, b: float) -> float:
        # TODO(aluno): implementar subtracao.
        """Metodo subtract foi implementado."""
        return a - b

    def multiply(self, a: float, b: float) -> float:
        # TODO(aluno): implementar multiplicacao.
        """Metodo multiply foi implementado."""
        return a * b

    def divide(self, a: float, b: float) -> float:
        # TODO(aluno): implementar divisao e tratar divisao por zero.
        """Metodo divide foi implementado."""
        if b == 0:
            raise ValueError("O divisor nao pode ser zero.")
        return a / b
