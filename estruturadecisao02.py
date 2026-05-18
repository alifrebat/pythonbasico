"""
    OPERADORES LÓGICO

    TABELA VERDADE
    ****** CONJUNÇÃO (E - AND - &&) *******
    VV -> V
    VF -> F
    FV -> F 
    FF -> F

    ****** DISJUNÇÃO (OU - OR - ||) *******
    VV -> V
    VF -> V
    FV -> V
    FF -> F

    ****** NEGAÇÃO (NÃO - NOT - !) *******
    VV -> V -> F
    VF -> V -> F
    FV -> V -> F
    FF -> F -> V
"""
#PERMITIDO SE A PESSOA IDADE >= 18 E DEPÓSITO INICIAL >= 5000
nome = input("DIGITE O NOME DO CLIENTE \n")
idade = int(input("DIGITE A IDADE \n"))
deposito = float(input("DIGITE O DEPÓSITO INICIAL \n"))

if idade >= 18 or deposito >= 5000 :
    print(f"{nome}, ABERTURA DE CONTA AUTORIZADA")
else:
    print(f"{nome}, ABERTURA DE CONTA NÃO AUTORIZADA")



