from Classes.ContaBancaria import ContaBancaria

conta = ContaBancaria(
    titular="Luiz",
    saldo=20,
    bandeira="Inter",
    tipo_conta="Corrente",
    chave_pix="897287304628626384628"
)

conta.depositar(30)
conta.sacar(60)
conta.sacar(40)

print(f"chave pix do {conta.titular}: {conta.chave_pix}")