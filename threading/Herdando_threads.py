import time
import  threading

'''
    Herdando um classe, com modulo threading.
'''

class meuAndroid(threading.Thread):
    def __init__(self, nome):   # contrutor da primeira base de codigo.
        super().__init__()
        self.nome = nome

    def run(self):
        for i in range(11):
            time.sleep(1)
            print(f'{self.nome} {i}')

t1 = meuAndroid('CARREGANDO')   # estancia do threading
t1.start()
t1.join()