# importe as bibliotecas.
# crie um tarefa com um argumento nome
# crie a estancia, e execute-o em thread
'''
    thread apartir de um argumento.
'''
import time
import threading

def __TAREFA__(args):
    for i in range(4):
        print(f'{args}\n executando em thread {i}')
        time.sleep(1)

t1 = threading.Thread(target=__TAREFA__, args=('threading on',))

t1.start()

t1.join()
