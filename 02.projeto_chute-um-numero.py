#Chute um número: O programa vai escolher um número aleatoriamente e o usuário vai tentar acertar dando palpites. Se em sua tentativa o usuário errar, o programa vai ajudar dizendo para  um número mais alto ou mais baixo.#

import random

valor_aleatorio = random.randint(1,10)
acertou = False

while acertou == False:
    chute= int(input('Chute um número entre 1 e 10: '))
    if chute > valor_aleatorio:
        print('Chute um valor mais baixo!')

    elif chute < valor_aleatorio:
        print('Chute um valor mais alto!')

    else:
        print('Você acertou!')
        acertou = True







