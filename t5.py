def achar_intervalos(valor:int, intervalos:list, num_intervalos:int):
    escolhidos = []
    atual = 0
    i = 0

    while atual < valor:
        melhor = None
        max_r = -100001

        while i < num_intervalos and intervalos[i][0] <= atual:
            if intervalos[i][1] > max_r:
                max_r = intervalos[i][1]
                melhor = intervalos[i]
            i += 1
        
        # Se não achou nenhum intervalo que expanda a cobertura, é impossível
        if melhor is None or max_r <= atual:
            break

        escolhidos.append(melhor[:-1])
        atual = max_r

    return escolhidos

v = int(input())
n = int(input())
intervalos = []

for _ in range(n):
    l, r = input().split()
    l, r = int(l), int(r)
    tam = r-l
    intervalos.append([l,r,tam])

intervalos_ordenados = sorted(intervalos, key=lambda item: (item[0], -item[1]))

result = achar_intervalos(v, intervalos_ordenados, n)

if result == []:
    print("0")
elif result[-1][1] < v:
    print("0")
else:
    result.sort(key=lambda item: item[0])
    t = len(result)
    print(t)
    for i in range(t):
        print(*(result[i])) 