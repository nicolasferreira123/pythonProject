# Estrutura Condicional

Bem_vindo = 'X'
bem = ""
while not bem == Bem_vindo:
    bem = input('Aperte X para iniciar:').upper()
    ativo = True
    if not ativo: # not inverte o valor da variavel. EXEMPLO negativo vira positivo e vice verso
        print('')
    else:
        print('Usuario 03')
print('Bem Vindo a Derry!!!')
nome = input('Fale me seu nome:')
print(f'seu nome invertido fica {nome[::-1]}')
sub = input('geek Brasil escolha um aletra para substituir:')
num = 'geek brasil'
print(num.replace('b','p'))
idade = int(input('Qual é sua idade?'))
if idade == 18:
    print(f'{idade} ANOS!!!')
    print('HAHAA BEM QUE EU PENSEI!!!')
elif idade < 18:
    print(f'{idade} ANOS!!!')
    print('Por pouco...')
else:
    print('HAHAA, Bem velho')

quantidade = int(input('Quantos personagens voce quer ter?'))
nome = []
for n in range(1, quantidade+1): # ele realizara o loop, baseado na informaçao inviada para a variavel
    personagens = input(f'Fale o nome cada um deles:') # loop
    nome.append(personagens)
    print(f'foram {n}/{quantidade}') # dentro do for tbm é um loop
print(f'os nomes foram esses {nome}') # está fora do looop


print('um nome da lista é', nome[1]) # escohi um nome na lista da variavel baseado em sua posiçao numerica

resposta = input('quer ver a posiçao numerica de um dos nomes?').upper() # upper para a resposta bater com o 'SIM' em maiusculo
if resposta == 'SIM':
    print('Essa é a posicao e a letras de um dos nomes que voce escolheu')
    for valor in enumerate(nome[1]): # nome[1] para ter um nome especifico da lista (ainda nao sei deixar em um aleatorio)
        print(valor, end='') # end= '', para o valor fica tudo na mesma linha
else:
    print('Tá bom')

Fim ='FIM'
print(Fim)

print('kjkfjashfasjajvfjafvjasfasfs')


