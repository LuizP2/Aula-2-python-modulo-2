def separa(titulo):
    print(25*"=", titulo, 25*"=")

separa("Função simples")
def beber_agua():
    print("Pegando o copo...")
    print("Abrindo a torneira...")
    print("Enchendo o copo...")
    print("Fechando a torneira...")
    print("Bebendo agua...")
beber_agua()

separa("função completa")

def fazer_sanduiche(pao, recheio):
    return f"Fazendo sanduiche com pão {pao} e recheio de {recheio}"

sanduiche1 = fazer_sanduiche("integral", "motadela")
sanduiche2 = fazer_sanduiche("de forma", "presunto")
print(sanduiche2)

separa("função completa 2")
def media(numero1, numero2):
    return (numero1 + numero2) / 2

resultado = media( 9, 6)
print(f"Media: {resultado}")