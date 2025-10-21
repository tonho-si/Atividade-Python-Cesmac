# Questão 1

def login (email, senha):
    if email == "admin" and senha == "admin":
        return True
    else:
        return False
    
email = input("Digete seu email:")
senha = input("Qual a sua senha:")

login(email, senha)

# Questão 2

def desconto (valor):
    final = valor * 0.9
    return final
valor = int(input("Qual o valor de seu produto? "))
desconto(valor)
final = desconto(valor)
print(final)


# Questão 3

from txp import funcao_bolsa
preco = float(input("Quanto que custa sua ação?"))
resultado = funcao_bolsa(preco)

#arquivo txp da questão 3

def funcao_bolsa (preco):
    if preco > 150.99:
        print("Ação esta cara! Compre com cuidado.")
    else:
        print("Ação esta barata!")

# Questão 4

def pessoa(idade):
    if idade >= 18:
        print('Maior de idade')
    else:
        print('Menor de idade')

# Questão 5

def usuario(peso, altura):
    imc = peso / (altura * 2)
    return imc

def funcao_imc(imc):
    if imc < 18.5:
        print('Abaixo do peso')
    elif imc < 25:
        print('Peso normal')
    else:
        print('Acima do peso')

# Questão 6

def imposto(valor):
    imposto = valor * 1.15
    return imposto


# QUESTÕES DE TRY EXPECT

# Questão 1
try:
   num1 = int(input("Digite o primeiro valor: "))
   num2 = int(input("Digite o segundo valor que ira dividir: "))
   resultado = num1 / num2
   print(resultado)
except :
   print("Digite um valor valido!")

# Questão 2
try:
    num = int(input("Digite um numero: "))
    print(f"O numero escolhido foi: {num}")
except ValueError:
    print("Escolha um numero!")

# Questão 3
try:
   num1 = int(input("Digite o primeiro valor: "))
   num2 = int(input("Digite o segundo valor que ira dividir: "))
   resultado = num1 / num2
   print(resultado)
except ZeroDivisionError:
   print("Não se divide com 0!")
except ValueError:
   print("Digite um valor valido!")
except :
    print("Erro indeterminado...")

# Questão 4 
try:
   num1 = int(input("Digite o primeiro valor: "))
   num2 = int(input("Digite o segundo valor que ira dividir: "))
   resultado = num1 / num2
   print(resultado)
except ZeroDivisionError:
   print("Não se divide com 0!")
