# importe as bibliotecas
# crie uma tarefa com um argumento. tempo
# percorra esse tempo.
# declare o threading em uma variavel, e inicie

import time
import threading

def Alarm_Clock(tempo):

    for i in range(tempo):
        time.sleep(tempo)
        print(f'thread iniciado {i}')

t1 = threading.Thread(target=Alarm_Clock, args=(1,))
t2 = threading.Thread(target=Alarm_Clock, args=(2,))

def __Func__():

    t1.start()
    t2.start()

    t1.join()
    t2.join()

    print('-> fim do processo.')

__Func__()


