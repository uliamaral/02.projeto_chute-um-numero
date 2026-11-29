#Chute um número: O programa vai escolher um número aleatoriamente (dentro do intervalo escolhido pelo usuário) e o usuário vai tentar acertar dando palpites. Se em sua tentativa o usuário errar, o programa vai ajudar dizendo para chutar um número mais alto ou mais baixo.#

import random

valor_minimo = int(input('Bem-vindo ao jogo Chute um Número! Defina agora o seu intervalo de chute. Digite o menor número do intervalo: '))

valor_maximo = int(input('Digite agora o maior número do intervalo: '))

valor_aleatorio = random.randint(valor_minimo,valor_maximo)
acertou = False

while acertou == False:
    chute= int(input(f'Chute um número entre {valor_minimo} e {valor_maximo}: '))
    if chute > valor_aleatorio:
        print('Chute um valor mais baixo!')

    elif chute < valor_aleatorio:
        print('Chute um valor mais alto!')

    else:
        print('Você acertou!')
        acertou = True

input('\nPressione Enter para sair...')


#pontos de melhoria:
#se o usuário digitar um número mínimo maior do que o número máximo o programa deve inverter automaticamente.
#se o usuário digitar uma letra o programa deve informar que só aceita números e perguntar de novo.
#se p usuário digitar um número decimal vai funcionar do mesmo jeito? E se ele colocar um número negativo no intervalo, vai funcionar?










