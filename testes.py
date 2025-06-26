lista = list()

qtd_num = int(input('quantidade\n'))

for i in range(qtd_num):
    lista.append(int(input()))

target = int(input('Número de target\n'))

for i in range(qtd_num):
    for j in range(i+1, qtd_num):
        if lista[i] + lista[j] == target:
            print(lista[i], lista[j])