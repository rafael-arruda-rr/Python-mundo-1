from time import sleep
from random import randint
print('='*10)
print('\033[1;31mJOKENPÔ\033[0m')
print('='*10)
print('Opções: [1] PEDRA [2] PAPEL [3] TESOURA')
computador = randint(1, 3)
jogador = int(input('Escolha: '))
print('\033[1mJO...')
sleep(1.0)
print('KEN...\033[0m')
sleep(1.0)
print('\033[1;31mPÔ!!!\033[0m')
if jogador == computador:
  print('\033[1mEMPATE!\033[0m')
elif jogador == 1 and computador == 3 or jogador == 2 and computador == 1 or jogador == 3 and computador == 2:
  print('\033[1;32mVOCÊ VENCEU!\033[0m')
elif jogador in (1, 2, 3):
  print('\033[1;31mVOCÊ PERDEU!\033[0m')
else:
  print('\033[1mJogada invalida!\033[0m') 

