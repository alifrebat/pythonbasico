"""
    ESTRUTURA DE DECISÃO

    OPERADORES RELACIONAIS 
    == : IGUALDADE
    >  : MAIOR QUER
    <  : MENOR QUER
    >= : MAIOR OU IGUAL A
    <= : MENOR OU IGUAL A
    != : DIFERENTE 
    
    OPERADORES LÓGICOS
    and : E
    or  : OU
    not : NEGAÇÃO
"""
idade = int(input("DIGITE SUA IDADE \n"))

if  idade < 13:
    print("Criança")
elif idade < 18:
    print("Adolescente")
elif idade < 60:
    print("Adulto")
else:
    print("Idoso")


