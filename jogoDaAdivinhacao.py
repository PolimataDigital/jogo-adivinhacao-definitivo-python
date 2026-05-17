import random

def validacaoEntrada(mensagem,comeco,limiteMaximo):
    while True:
        entrada= input(mensagem)

        if entrada.strip()=="":#exatamente a mesma função que o trim do js
            print(f'Digite uma entrada válida que seja de {comeco} a {limiteMaximo}\n')
            continue

        try: #tente converter para inteiro
            numero=int(entrada)
        except ValueError: #se der erro tente
            print(f'Digite uma entrada válida que seja de {comeco} a {limiteMaximo}\n')
            continue

        if numero <comeco or numero>limiteMaximo:
            print(f'Digite um número de {comeco} a {limiteMaximo}\n')
            continue

        return numero
    
def validacaoEntradaDificuldade(mensagem):
    while True:
        entrada= input(mensagem)

        if(entrada.strip()==""):
            print('Digite uma dificuldade válida\n')
            continue
        
        entrada=entrada.lower()

        if entrada!='f' and entrada!='m' and entrada!='d':
            print('Digite uma entrada válida\n')
            continue
        return entrada
    
def validarContinuacao(mensagem):
    while True:
        entrada= input(mensagem)

        if entrada.strip()=="":
            print('Digite somente "s"(sim) ou "n"(não)\n')
            continue

        entrada=entrada.lower()
        if entrada!='s' and entrada!='n':
            print('Digite somente uma entrada válida\n')
            continue

        return entrada
    
def sortearNumero(comeco,limiteMaximo):
    return random.randint(comeco,limiteMaximo)#diferente do js, ele já inclui o "math.floor"

def validarContinuacaoParaOComputador(mensagem):
    while True:
        entrada=input(mensagem)

        if entrada.strip()=="":
            print('Digite apenas "sim", "menor", "maior"\n')
            continue

        entrada=entrada.lower()
        if entrada !="sim" and entrada!="maior" and entrada!="menor":
            print('Digite uma entrada válida')
            continue
        
        return entrada
    

def computadorAdivinha (comeco,limiteMaximo,vitorias,derrotas,tentativas): 
    baixo=comeco
    alto=limiteMaximo

    print(f'Pense em um número de {comeco} a {limiteMaximo} e não me diga!')

    while True:
        if baixo>alto:
            print('Você trapaceou! Impossível ganhar assim')
            derrotas+=1
            break

        chute=baixo+(alto-baixo)//2
        print(f'Meu chute é: {chute}')

        resposta=validarContinuacaoParaOComputador("Digite sim se eu acertei. Caso eu errei: Seu numero e MAIOR ou MENOR que meu chute? \n")

        if resposta=="sim":
            print('Acertei! Sou o cara!\n')
            vitorias+=1
            break
        elif resposta=="maior":
            baixo=chute+1
            tentativas-=1
            print(f'Tentativas restantes: {tentativas}\n')
        elif resposta=="menor":
            alto=chute-1
            tentativas-=1
            print(f'Tentativas restantes: {tentativas}\n')

        if tentativas==0:
            print("Minhas tentativas acabaram! Perdi :(")
            derrotas+=1
            break

    return vitorias,derrotas,tentativas

def validarModoDeJogo(mensagem):
    while True:
        entrada=input(mensagem)
        
        if entrada.strip()=="":
            print('Digite apenas 1 ou 2!')
            continue

        try: 
            numero =int(entrada)
        
        except ValueError:
            print('Digite apenas 1 ou 2')
            continue

        if numero!=1 and numero!=2:
            print('Digite apenas 1 ou 2')
            continue
        
        return numero
    
continuarAjogar=True
vitorias=0
derrotas=0
vitoriasMaquina=0
derrotasMaquina=0

while continuarAjogar:
    modoDeJogo=validarModoDeJogo("Escolha o modo de jogo:\n1-Voce adivinha\n2-O computador adivinha ")
    print("----Seja bem-vindo(a) ao jogo da adivinhacao----")
    limiteMaximo=0
    tentativas=0
    chute=0

    dificuldade=validacaoEntradaDificuldade("Que dificuldade voce quer jogar?\n Facil(F), Medio(M), Dificil(D)\n")

    if dificuldade=="f":
        tentativas=10
        limiteMaximo=50
    elif dificuldade=="m":
        tentativas=5
        limiteMaximo=100
    elif dificuldade=="d":
        tentativas=3
        limiteMaximo=500


    if modoDeJogo==1:
        numeroSorteado=sortearNumero(1,limiteMaximo)
        while True:
            chute=validacaoEntrada(f"Chute um número de 1 a {limiteMaximo}: \n", 1,limiteMaximo)

            if chute!=numeroSorteado:
                print("Você erro o número, tente novamente\n")
                tentativas-=1
                print(f'Tentativas restantes: {tentativas}\n')
                
                if chute <numeroSorteado:
                    print('Dica: O numero secreto e maior do que o que voce digitou!\n')
                elif chute > numeroSorteado:
                    print("Dica: O numero secreto e menor do que o que voce digitou!\n")

                if tentativas==0:
                    print('Suas chances acabaram! Você perdeu!')
                    print(f'O número secreto era: {numeroSorteado}')
                    derrotas+=1
                    break
            else:
                print('Voce acertou o numero!')
                vitorias+=1
                break

        print(f'Placar: {vitorias} vitorias e {derrotas} derrotas')

    elif modoDeJogo==2:
        resultado=computadorAdivinha(1, limiteMaximo, vitoriasMaquina, derrotasMaquina, tentativas)
        vitoriasMaquina = resultado[0]  # primeiro valor — vitorias
        derrotasMaquina = resultado[1]  # segundo valor — derrotas
        print(f'Placar máquina: {vitoriasMaquina} vitorias e {derrotasMaquina} derrotas')

    decisaoContinuar=validarContinuacao("Deseja continuar? (s/n): ")
    continuarAjogar=(decisaoContinuar=='s')

    if decisaoContinuar!='s':
        print('Fim de jogo!')