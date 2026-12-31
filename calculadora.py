try:
    n1 = float(input('Digite um número: ').replace(',','.'))
    op = input('Digite um operador (+,-,*,/): ').strip()
    n2 = float(input('Digite outro número: ').replace(',','.'))
except ValueError:
    print('Número inválido')
else:
    match op:
        case '+':
            print('O resultado da soma: {}'.format(n1 + n2))
        case '-':
            print('O resultado da subtração: {}'.format(n1 - n2))
        case '*':
            print('O resultado da multiplicação: {}'.format(n1 * n2))
        case '/':
            if n2 == 0:
                print('Não é possível dividir por zero')
            else:
                print('O resultado da divisão: {}'.format(n1 / n2))
        case _:
                print('Operador inválido')
