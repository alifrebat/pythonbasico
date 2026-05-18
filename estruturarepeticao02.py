#WHILE
op = 's'
""""
while op == 's':
    txt = input('Digite algo \n')
    print(txt)

    op = input('DESEJA CONTINUAR A DIGITAR ALGO? \n (s/n): ')
"""
#CONTADOR E ACUMULADOR
cont = 0
acum = 0.0
valor = 0.0

while valor >= 0:
    valor = float(input("DIGITE UM VALOR \n"))
    
    if valor >= 0:
        cont += 1
        acum += valor

print(f"TOTAL DE NÚMERO DIGITADO É {cont}")
print(f"A SOMA DOS NÚMERO DIGITADO É {acum}")


