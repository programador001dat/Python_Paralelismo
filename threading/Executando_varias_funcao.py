# importe as bibliotecas
# crie 3 tarefas.
# armazene as funções dentro de um array.
# corra o array, e nos mostre o resultado em threading.
'''
    1. Um processo thread permite executar simulteneamente varios processos.
'''
import time
import threading

def __CORRER__():
    time.sleep(1)
    print('Estou correndo de um cachorro.')

def __LAVAR__():
    time.sleep(2)
    print('Estou lavando roupa agora!')

def __ALMOCO__():
    time.sleep(3)
    print('Estou almoçando agora, E aí vai almoçar tambem?')

array = [
    threading.Thread(target=__CORRER__),
    threading.Thread(target=__LAVAR__),
    threading.Thread(target=__ALMOCO__),
]

for i in array:
    i.start()

for r in array:
    i.join()

print('-> fim do processo.')