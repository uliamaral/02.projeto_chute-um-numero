#Chute um número: O programa vai escolher um número aleatoriamente (dentro do intervalo escolhido pelo usuário) e o usuário vai tentar acertar dando palpites. Se em sua tentativa o usuário errar, o programa vai ajudar dizendo para chutar um número mais alto ou mais baixo.#

import random
import time
import msvcrt
import math


#Na fala do oraculo, em vez de simplesmente travar o código com time.sleep(), da pra verificar se o usuário pressionou alguma tecla durante o intervalo entre uma letra e outra (impaciente, querendo ver a frase toda de uma vez). Se ele apertar qualquer tecla (como Enter ou Espaço), o loop vai imprimir o resto da frase instantaneamente.

def oraculo_fala(texto, velocidade=0.04):
    pular = False
    
    for letra in texto:
        print(letra, end='', flush=True)
        
        if pular == False:
            if msvcrt.kbhit():
                msvcrt.getch() #Limpa a tecla pressionada da memória para não atrapalhar o próximo input()
                pular = True
            else:
                time.sleep(velocidade)
                
    print() # Pula para a próxima linha quando terminar a frase
                


#valor_minimo = int(input('Bem-vindo ao jogo Chute um Número!  Defina agora o seu intervalo de chute. Digite o menor número do intervalo: '))

print("\n\n") # Dá um respiro do topo da janela
print("      ✦  ────────────────────────────────────────  ✦")
print("              O  O R Á C U L O  O C U L T O      ")
print("      ✦  ────────────────────────────────────────  ✦")
print("\n")

time.sleep(1) # Pausa dramática de 1 segundo antes da primeira fala

#Para criar o efeito typewriter combinamos um laço for para percorrer cada letra do texto, a função time.sleep() para dar o intervalo entre elas e sys.stdout.flush() para forçar o terminal a mostrar a letra imediatamente na tela. Para não precisar repetir essa lógica toda vez que o Oráculo falar, crie uma função chamada oraculo_fala() no início do seu código:


oraculo_fala("Os véus do tempo se abrem, mas o infinito é vasto demais para os olhos mortais.\n")

time.sleep(0.5)

oraculo_fala("O número que você procura está escrito nas estrelas, aguardando para ser revelado...")

time.sleep(0.7)

input("\n[Deseja continuar? Aperte Enter.]\n")

oraculo_fala("Para que eu possa guiar a sua intuição, precisamos delimitar o campo onde essa verdade se esconde.")

time.sleep(0.5)

oraculo_fala("\nO destino recompensa os ousados, mas pune os imprudentes. Eu permito que você mesmo decida o tamanho da sua provação: um caminho curto e seguro, ou um labirinto imenso e traiçoeiro.")

time.sleep(0.5)

oraculo_fala("\nEsteja ciente de que o número de tentativas revelará a verdadeira natureza do seu espírito no final da sua jornada...")

time.sleep(0.7)

input("\n[Pressione Enter para continuar...]\n")

#Para o sistema de classificação ficar justo, o ideal é não usar um número fixo de chutes (já que acertar em 5 tentativas num intervalo de 1 a 10 é ruim, mas num intervalo de 1 a 1.000 é excelente). O mais equilibrado é basear as categorias em porcentagem de eficiência ou comparação com a busca binária (o máximo de chutes que uma estratégia perfeita levaria, que é logarítmo de intervalo a base 2).


# LOOP PRINCIPAL DE PARTIDAS
while True:
    while True:
        oraculo_fala("Trace a primeira fronteira do seu desafio. Qual é o MENOR número possível?")
        entrada = input("> ")
        
        try:
            valor_minimo = int(entrada)
            
            if valor_minimo < 0:
                oraculo_fala("O Oráculo não lida com sombras negativas. Digite um número a partir de 0.\n")
            else:
                break  # O número é inteiro e positivo/zero: sai do loop e segue o jogo!
                
        except ValueError:
            oraculo_fala("Isso não é um número inteiro válido. Concentre-se e tente novamente.\n")

    print()

    while True:
        oraculo_fala("E qual é o MAIOR número possível?")
        entrada = input("> ")
        
        try:
            valor_maximo = int(entrada)
            
            if valor_maximo < 0:
                oraculo_fala("O Oráculo não lida com sombras negativas. Digite um número a partir de 0.\n")
            else:
                break  #O número é inteiro e positivo/zero: sai do loop e segue o jogo!
                
        except ValueError:
            oraculo_fala("Isso não é um número inteiro válido. Concentre-se e tente novamente.\n")


    #comentário do Oráculo sobre o tamanho do intervalo escolhido:

    tamanho_intervalo = valor_maximo - valor_minimo + 1

    print() # Apenas para dar um respiro visual antes da reação

    if tamanho_intervalo <= 15:
        oraculo_fala("Um caminho estreito e seguro... Você busca respostas fáceis, mortal. Que seja.")
    elif tamanho_intervalo <= 100:
        oraculo_fala("Um campo equilibrado. Nem covarde, nem imprudente. A névoa começa a se formar...")
    elif tamanho_intervalo <= 1000:
        oraculo_fala("Interessante... Você não teme se perder na escuridão. As estrelas observam sua ousadia.")
    else:
        oraculo_fala("Um abismo colossal! Apenas uma mente extraordinária (ou completamente insana) ousaria olhar tão longe.")

    print()

    numero_secreto = random.randint(valor_minimo,valor_maximo)


    oraculo_fala("\n... Que comece a sua busca ...")

    #Frases variadas para dicas de chute um número "maior" ou "menor":

    dicas_maior = [
        "As sombras sussurram que o número é MAIOR...",
        "Você olhou baixo demais. Eleve a sua visão.",
        "O eco vem das alturas... tente um valor mais alto."
    ]

    dicas_menor = [
        "Sua visão foi longe demais. O segredo está MAIS ABAIXO...",
        "Você subiu além das estrelas. Desça um pouco.",
        "O número se esconde nas profundezas... tente um valor menor."
    ]

    # Na hora de responder no if/elif:
    # oraculo_fala(random.choice(dicas_maior))


    tentativas = 0
    acertou = False
    while acertou == False:
        print()
        oraculo_fala("Qual número a sua intuição revela?")
        entrada_chute = input("> ")

        try:
            chute = int(entrada_chute)
        except ValueError:
            oraculo_fala ("Isso não é um número válido. Concentre-se no plano numérico.")
            continue # Volta para o início do while sem somar tentativa e sem quebrar o jogo

        tentativas = tentativas + 1

        # Caso o jogador chute fora dos limites que ele mesmo criou
        if chute < valor_minimo or chute > valor_maximo:
            oraculo_fala(f"Você olha para fora do círculo! O segredo está entre {valor_minimo} e {valor_maximo}.")

        # Caso o chute seja MAIOR que o segredo
        elif chute > numero_secreto:
            oraculo_fala(random.choice(dicas_menor))

        # Caso o chute seja MENOR que o numero_secreto
        elif chute < numero_secreto:
            oraculo_fala(random.choice(dicas_maior))

        # Caso o jogador acerte
        elif chute == numero_secreto:
            acertou = True
            print("\n   ─────────────────────────────────────────────   ")
            oraculo_fala("    A busca terminou. O mistério foi desvendado.", velocidade=0.06)
            print("   ──────────────────────────────────────────────   ")


    #Fim de Jogo (Categorias)

    #Calcula o tamanho do intervalo e o limite ideal de chutes (Busca Binária)

    tamanho_intervalo = valor_maximo - valor_minimo + 1

    # Evita erro matemático (log2 de 0 ou 1) caso o jogador tenha escolhido um intervalo minúsculo
    if tamanho_intervalo <= 1:
        chutes_ideais = 1
    else:
        chutes_ideais = math.ceil(math.log2(tamanho_intervalo))

    time.sleep(1)

    
    oraculo_fala(f"\nNos registros antigos, os mais sábios atravessaram este mesmo labirinto em até {chutes_ideais} {'passo' if chutes_ideais == 1 else 'passos'}. Você precisou de  {tentativas}.\n")
    time.sleep(1)


    oraculo_fala("O julgamento está feito. Aqui está a minha proclamação:\n", velocidade=0.05)

    time.sleep(1.5)

    # 2. Classificação nas 4 Categorias
    if tentativas == 1:
        oraculo_fala("✦ Diante do Abismo e das Estrelas, eu te sagro: O VIDENTE SUPREMO. ✦\n", velocidade=0.05)
        oraculo_fala("Inacreditável... A névoa nem sequer ousou se erguer diante de você. A própria visão do cosmos habita em sua mente.")

    elif tentativas <= chutes_ideais:
        oraculo_fala("✦ Pelas leis da luz e da razão, eu te nomeio: O ILUMINADO. ✦\n", velocidade=0.05)
        oraculo_fala("Impressionante. Sua mente cortou a escuridão como uma lâmina afiada. Poucos mortais caminham com tamanha clareza.")

    elif tentativas <= math.ceil(chutes_ideais * 1.5):
        oraculo_fala("✦ Pela força da tua vontade, eu te declaro: O VIAJANTE PERSISTENTE. ✦\n", velocidade=0.05)
        oraculo_fala("As sombras tentaram confundir seus passos, mas sua determinação foi mais forte que a dúvida. Você conquistou a saída por mérito próprio.")

    else:
        oraculo_fala("✦ Sob o olhar silencioso da eternidade, resta-te a marca de: O PERDIDO NO ABISMO. ✦\n", velocidade=0.05)
        oraculo_fala("O infinito quase o engoliu... Você vagou cegamente pela escuridão antes de finalmente encontrar a luz. Medite antes da próxima travessia.")

    print("\n\n─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─\n\n")

    oraculo_fala("Deseja consultar as estrelas novamente? (S para sim / qualquer outra tecla para sair)")
    jogar_novamente = input("> ").strip().upper()

    if jogar_novamente != "S":
        oraculo_fala("\nOs véus se fecham. Até a próxima busca, mortal.")
        time.sleep(2)
        break
    print("\n\n" + "─" * 56 + "\n\n")


    input("\n[Pressione Enter para fechar o portal do Oráculo...]")

    









