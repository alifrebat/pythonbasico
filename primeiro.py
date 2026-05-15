#Comentário simples

"""
    Comentário de múltiplas 
    Linhas
"""
#COMANDO DE SAÍDA
print("Olá mundo")

#DECLARANDO VARIÁVEL
texto = "Tipo de dados String"
numInteiro = 10
numDecimal = 10.5
verdadeFalso = False
verdadeFalso2 = True

#COMANDO DE SAÍDA CONCATENADO
print(texto)
print("Variável sting ", texto)
print(f"Variável com função {texto}")
print(f"Tipo inteiro {numInteiro}")
print(f"Número decimal {numDecimal}")
print(f"Verdadeiro ou falso 01 {verdadeFalso}")
print(f"Verdadeiro ou falso 0 {verdadeFalso2}")

a, b, c = 1, 2, 3 
print(a)
print(b)
print(c)

x = y = z = 0
print(x)
print(y)
print(z)

#COMANDO DE ENTRADA
#txt = input("DIGITE ALGO \n")

#print(txt)

num = int(input("Digite um número um inteiro \n"))

print(num * 2)

valor = float(input("Digite um valor decimal \n"))

print(valor)

#OPERADORES MATEMÁTICOS
"""
    + -> SOMA
    - -> SUBTRAÇÃO
    * -> MULTIPLICAÇÃO
    / -> DIVISÃO
    % -> MÓDULO (RESTO DA DIVISÃO)
    ** -> POTÊNCIA (EXPONENCIAL)
"""

num1 = 4
num2 = 5

print(f"A SOMA ENTRE {num1} + {num2} É {num1 + num2}")
print(f"A SUBTRAÇÃO ENTRE {num1} - {num2} É {num1 - num2}")
print(f"A MULTIPLICAÇÃO ENTRE {num1} * {num2} É {num1 * num2}")
print(f"A DIVISÃO ENTRE {num1} / {num2} É {num1 / num2:.2f}")
print(f"O RESTO DA DIVISÃO {num1} % {num2} É {num1 % num2}")
print(f"A POTÊNCIA ENTRE {num1} ** {num2} É {num1 ** num2:.2f}")



