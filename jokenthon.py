from time import sleep
from random import choice
print('='*30)
print('\033[1;31m JOKENTHON')
print('\033[30m='*30)
print('\033[1;30m Bem vindo a jokenthon!')
print('\033[1;32;43m Suas opções: [0] PEDRA [1] PAPEL [2] TESOURA')
itens = ('pedra','papel','tesoura')
computador = choice ((0, 1, 2))
jogador = int(input('Qual a sua jogada? '))
if jogador not in (0, 1, 2):
  print('\033[31;47mInválido! \033[30mEscolha apenas 0, 1 ou 2')
else:
  print('\033[1;31;47mJO...')
  sleep(1.0)
  print('KEN...')
  sleep(1.0)
  print('PÔ!!!')
  sleep(1.0)
  if jogador == computador:
    print('\033[1;33;40mEMPATE!')
  elif (jogador == 0 and computador == 2 or jogador == 1 and computador == 0 or jogador == 2 and computador == 1):
    print('\033[1;32;40mVITÓRIA!')
  else:
    print('\033[1;31;40mVOCÊ PERDEU!')
