#Chute um número: O programa vai escolher um número aleatoriamente (dentro do intervalo escolhido pelo usuário) e o usuário vai tentar acertar dando palpites. Se em sua tentativa o usuário errar, o programa vai ajudar dizendo para chutar um número mais alto ou mais baixo.#

import random
import time
import msvcrt
import math

#Na fala do oraculo, em vez de simplesmente travar o código com time.sleep(), da pra verificar se o usuário pressionou alguma tecla durante o intervalo entre uma letra e outra (impaciente, querendo ver a frase toda de uma vez). Se ele apertar qualquer tecla (como Enter ou Espaço), o loop imprime o resto da frase instantaneamente.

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
print("                 O  O R Á C U L O  O C U L T O      ")
print("      ✦  ────────────────────────────────────────  ✦")
print("\n")

time.sleep(1) # Pausa dramática de 1 segundo antes da primeira fala

#Para criar o efeito typewriter combinamos um laço for para percorrer cada letra do texto, a função time.sleep() para dar o intervalo entre elas e sys.stdout.flush() para forçar o terminal a mostrar a letra imediatamente na tela. Para não precisar repetir essa lógica toda vez que o Oráculo falar, crie uma função chamada oraculo_fala() no início do seu código:


oraculo_fala("Os véus do tempo se abrem, mas o infinito é vasto demais para os olhos mortais.\n")

time.sleep(0.5)

oraculo_fala("Um número secreto já foi escrito nas estrelas, aguardando para ser revelado...")

time.sleep(0.7)

input("\n[Deseja continuar? Aperte Enter.]\n")

oraculo_fala("Para que eu possa guiar sua intuição, precisamos delimitar o campo onde essa verdade se esconde.")

time.sleep(0.5)

oraculo_fala("\nO destino recompensa os ousados, mas pune os imprudentes. Eu permito que você mesmo decida o tamanho da sua provação: um caminho curto e seguro, ou um labirinto imenso e traiçoeiro.")

time.sleep(0.5)

oraculo_fala("\nEsteja ciente de que o número de tentativas revelará a verdadeira natureza do seu espírito")

time.sleep(0.7)

input("\n[Pressione Enter para continuar...]\n")

#Para o sistema de classificação ficar justo, o ideal é não usar um número fixo de chutes (já que acertar em 5 tentativas num intervalo de 1 a 10 é ruim, mas num intervalo de 1 a 1.000 é excelente). O mais equilibrado é basear as categorias em porcentagem de eficiência ou comparação com a busca binária (o máximo de chutes que uma estratégia perfeita levaria, que é logarítmo de intervalo a base 2).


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

if tamanho_intervalo <= 10:
    oraculo_fala("✦ Um caminho estreito e seguro... Você busca respostas fáceis, mortal. Que seja.")
elif tamanho_intervalo <= 100:
    oraculo_fala("✦ Um campo equilibrado. Nem covarde, nem imprudente. A névoa começa a se formar...")
elif tamanho_intervalo <= 1000:
    oraculo_fala("✦ Interessante... Você não teme se perder na escuridão. As estrelas observam sua ousadia.")
else:
    oraculo_fala("✦ Um abismo colossal! Apenas uma mente extraordinária — ou completamente insana — ousaria olhar tão longe.")

print()

numero_secreto = random.randint(valor_minimo,valor_maximo)


oraculo_fala("\n✦ O número foi selado nas estrelas. Que comece a sua busca...")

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
acertou=False
while acertou == False:
    print()
    oraculo_fala("Qual número a sua intuição revela?")
    chute = int(input("> "))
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
        oraculo_fala("\n✦ Você encontrou a verdade!", velocidade=0.06)



#Fim de Jogo (Categorias)

#Calcula o tamanho do intervalo e o limite ideal de chutes (Busca Binária)

tamanho_intervalo = valor_maximo - valor_minimo + 1

# Evita erro matemático (log2 de 0 ou 1) caso o jogador tenha escolhido um intervalo minúsculo
if tamanho_intervalo <= 1:
    chutes_ideais = 1
else:
    chutes_ideais = math.ceil(math.log2(tamanho_intervalo))

time.sleep(1)

print("\n      ✦  ────────────────────────────────────────  ✦")

oraculo_fala(f"\nSeus passos foram contados: você precisou de {tentativas} tentativas.")

oraculo_fala("\nAgora posso ver a verdadeira natureza do seu espírito...\n", velocidade=0.05)

time.sleep(1.5)

# 2. Classificação nas 4 Categorias
if tentativas == 1:
    print("      [ TÍTULO REVELADO: O VIDENTE SUPREMO ]\n")
    oraculo_fala("Inacreditável... Os véus nem sequer precisaram se mover. Você olhou diretamente para o infinito e enxergou a verdade sem hesitar. A própria visão do Oráculo habita em você.")

elif tentativas <= chutes_ideais:
    print("      [ TÍTULO REVELADO: O ILUMINADO ]\n")
    oraculo_fala("Impressionante. Sua mente cortou a névoa como uma lâmina afiada. Poucos mortais possuem tamanha clareza e foco para ouvir o sussurro das estrelas tão rápido.")

elif tentativas <= math.ceil(chutes_ideais * 1.5):
    print("      [ TÍTULO REVELADO: O VIAJANTE PERSISTENTE ]\n")
    oraculo_fala("A névoa tentou confundir seus passos, mas sua determinação foi mais forte que a dúvida. Você tateou nas sombras, aprendeu com os erros e encontrou a luz.")

else:
    print("      [ TÍTULO REVELADO: O PERDIDO NO ABISMO ]\n")
    oraculo_fala("O infinito quase o engoliu... Você vagou cegamente pela escuridão, tropeçando nas próprias escolhas antes de finalmente encontrar a saída. Medite antes da próxima busca.")

print("\n      ✦  ────────────────────────────────────────  ✦\n")

        

    

#pontos de melhoria:
#se o usuário digitar um número mínimo maior do que o número máximo o programa deve inverter automaticamente.











