"""
    ARRAY DE OBJETOS
"""
import os

op = 'S'
totalRenda = 0.0
cont = 0

pessoas = []

while op.upper() == 'S':
    nm = input('DIGITE O NOME \n')
    idade = int(input('DIGITE A IDADE \n'))
    renda = float(input('DIGITE A RENDA \n'))

    pessoa = {
        "nome" : nm,
        "idade" : idade,
        "renda" : renda
    }

    pessoas.append(pessoa)

    totalRenda += pessoa.get("renda")

    op = input('DESEJA ADICIONAR OUTRA PESSOA \n S/N: ')
    
    os.system("cls")

print('***************** LISTA PESSOAS *****************')

for p in pessoas:
    cont += 1
    print(f"{cont} - {p.get("nome")} | {p.get("idade")} | R$ {p.get("renda"):.2f}")

print(f"TOTAL DE PESSOAS CADASTRADAS: {len(pessoas)}")
print(f"SOMA DAS RENDAS DAS PESSOAS CADASTRADAS: R$ {totalRenda:.2f}")