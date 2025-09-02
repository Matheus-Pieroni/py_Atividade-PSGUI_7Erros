# Interface simples

from conversor import cel_fah;
from conversor import fah_cel

while True:
    # Apresentação
    print('\n\t\t\t -- Conversor --\n')

    # Menu
    print('1. Converter ºC em ºF')
    print('2. Converter ºF em ºC') #Adicionei a conversão de Fahrenheit para Celsius
    print('3. Sair')

    # Ler a opção do usuário
    op = int(input('\nInforme a opção: '))

    if op == 1:
        # Entrada
        cel = float(input('Informe a temperatura em ºC: '))

        # Processamento
        fah = cel_fah(cel)

        # Saída
        print('\n{:.2f}ºC = {:.2f}ºF\n'.format(cel, fah))

    elif op == 2:
        # Entrada
        fah = float(input('Informe a temperatura em ºF: '))

        # Processamento
        cel = fah_cel(fah)

        # Saída
        print('\n{:.2f}ºF = {:.2f}ºC\n'.format(fah, cel))
        break

    elif op == 3:
        print('\nForte abraço!\n')
        break
    else:
        print(f'Opção {op} incorreta!')


# Main atualizada - Implementação de teste para o segundo tipo de conversão.