# Funções  
# Questão 01
# def autenticacao(email: str, senha: str) -> bool:
#     if email == "admin" and senha == "admin":
#         return True
#     else:
#         return False

# email = input("Digite seu email: ")
# senha = input("Digite a senha: ")

# print(autenticacao(email, senha))


# Questão 02
# def desconto(preco_produto):
#     return preco_produto - (0.10 * preco_produto)

# preco_produto = float(input("Digite o preço do produto: "))

# print(desconto(preco_produto))



# Questão 03
# from funcoes_bolsa import verificador_acoes

# valor_acao = float(input("Digite o valor da ação que deseja verificar: "))

# verificador_acoes(valor_acao)


# Questão 04
# def verificador_idade(idade: int) -> str:
#     if idade >= 18:
#         print("Maior de idade.")
#     else:
#         print("Menor de idade.")

# idade = int(input("Digite sua idade: "))

# verificador_idade(idade)


# Questão 05
# def calculo_imc(peso: float, altura: float) -> float:
#     return peso / altura**2

# def classificacao_imc(imc):
#     if imc < 18.5:
#         print("Abaixo do peso.")
#     elif 18.5 <= imc <= 24.9:
#         print("Peso normal.")
#     else:
#         print("Acima do peso.") 

# peso = float(input("Digite seu peso: "))
# altura = float(input("Digite sua altura: "))

# imc = calculo_imc(peso, altura)

# print(f"{calculo_imc(peso, altura):.2f}")
# classificacao_imc(imc)


# Questão 06
# def imposto(preco_produto: float) -> float:
#     return preco_produto + (0.15 * preco_produto)

# preco_produto = float(input("Digite o preço do produto: "))

# print(f"Preço do produto com imposto de 15%: R${imposto(preco_produto):.2f}")


# TRY EXCEPT
# Questão 01
# while True:
#     try:
#         numero1 = int(input("Digite um número: "))
#         numero2 = int(input("Digite outro número: "))

#         print(numero1 / numero2)
#         break
#     except ZeroDivisionError:
#         print("Erro: Não pode dividir por zero")
    

# Questão 02
# while True:
#     try:
#         numero = int(input("Digite um número: "))

#         print(numero)
#         break
#     except ValueError:
#         print("Erro: digite um número")


# Questão 03
# while True:
#     try:
#         numero1 = int(input("Digite um número: "))
#         numero2 = int(input("Digite outro número: "))

#         print(numero1 / numero2)
#         break
#     except ValueError:
#         print("Erro: digite um número")
#     except ZeroDivisionError:
#         print("Erro: Não pode dividir por zero")


# Questão 04
# def dividir(a, b):
#     return a / b

# while True:
#     try:
#         num1 = int(input("Digite um número: "))
#         num2 = int(input("Digite outro número: "))

#         print(dividir(num1, num2))
#         break
#     except ZeroDivisionError:
#         print("Erro: não é possível dividir por zero.")