# importe as biblioteca
# crie um função(tarefa).
# faca uma contagem de 1 até 10 em (1)milisegundos.
# nos mostre o resultado em threading.
'''
    1. Um thread(fio de execução) é uma unidade basíca de processamento dentro
    de um programa. È como um pedaço de um processo que pode ser executado de
    forma independente, permitindo que o programa faça varias coisas ao mesmo
    tempo.
    2. Em comunicação: Um thread é uma sequencía de mensagens é uma sequencia
    de mensagens relacionas, entre os programas(TAREFAS) importantes a serem
    executados. primeiro.
    3. Em processadores: Um thread pode ser um grupo de intruções dentro de um
    programa que são executados de forma sequencial.
    4. EM processadores: Um thread refere-se á capacidade do processador de ex
    ecutar várias tarefas simultaneamente, melhorando o desempenho.
'''

import time
import threading

def __TAREFA__():

    for i in range(11):
        print(f'Executando o threading {i} segundos.') # TAREFA concluida.
        time.sleep(2)   # milisegundos.

t1 = threading.Thread(target=__TAREFA__)    # estanciar para trabalhar simultaneamente no processador.
t1.start()  # iniciar
t1.join()   # espere.

print('-> fim do processo. ')