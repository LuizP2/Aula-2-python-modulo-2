def greeting(name): # Traz uma mensagem de boas vindas
    return f"Olá {name}, seja bem vindo!"

def two_times(n):
    return 2 * n

def is_pair(n): # Verifica se o numero é par
    if n % 2 == 0: return True
    return False

def bigger(a, b): # Retorna o maior número
    if a > b: return a
    return b















print(greeting("Luara"))
print(two_times(5))
print(is_evening(6))
print(bigger(10, 15))




def triangulo(n):
    for i in range(n):
        print(i * "*")

triangulo(15)