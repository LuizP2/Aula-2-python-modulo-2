class ContaBancaria:
    def __init__(
            self,
            titular: str,
            saldo: int,
            bandeira: str,
            tipo_conta: str | None = None,
            chave_pix: str | None = None
            ):
        self.titular = titular
        self.saldo = saldo
        self.tipo_conta = tipo_conta
        self.bandeira = bandeira
        self.chave_pix = chave_pix

    def depositar(self, valor):
        self.saldo += valor
        print(f"{self.titular} depositou R${valor}. Saldo atual: R${self.saldo}")

    def sacar(self, valor):
        if not self.saldo >= valor:
            print(f"saldo insuficiente! Seu saldo atual é R${self.saldo}")
            return

        self.saldo -= valor
        print(f"{self.titular} sacou R${valor}. Saldo atual: R${self.saldo}")


