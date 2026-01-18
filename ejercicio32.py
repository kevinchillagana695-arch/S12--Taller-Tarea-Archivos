#PARTE 2: ALGORITMOS DE ORDENAMIENTO
#Algoritmo de ordenamiento Quicksort

"""def quicksort_inplace(lista, inicio, fin):
    if inicio < fin:
        p = particion(lista, inicio, fin)
        quicksort_inplace(lista, inicio, p - 1)
        quicksort_inplace(lista, p + 1, fin)

def particion(lista, inicio, fin):
    pivote = lista[fin]
    i = inicio - 1

    for j in range(inicio, fin):
        if lista[j] <= pivote:
            i += 1
            lista[i], lista[j] = lista[j], lista[i]

    lista[i + 1], lista[fin] = lista[fin], lista[i + 1]
    return i + 1

datos = [8, 3, 1, 7, 0, 10, 2]
quicksort_inplace(datos, 0, len(datos) - 1)
print(datos)"""

#Otra forma 

"""def quicksort(lista):
    if len(lista) <= 1:
        return lista

    pivote = lista[len(lista) // 2]
    menores = [x for x in lista if x < pivote]
    iguales = [x for x in lista if x == pivote]
    mayores = [x for x in lista if x > pivote]
    return quicksort(menores) + iguales + quicksort(mayores)

numeros = [8, 3, 5, 2, 9, 1, 4]

ordenados = quicksort(numeros)

print("Lista original:", numeros)
print("Lista ordenada:", ordenados)"""

#Algoritmo de ordenamiento Mergersort
def merge_sort(lista):
    if len(lista) <= 1:
        return lista

    medio = len(lista) // 2
    izquierda = merge_sort(lista[:medio])
    derecha = merge_sort(lista[medio:])

    return merge(izquierda, derecha)

def merge(izq, der):
    resultado = []
    i = j = 0

    while i < len(izq) and j < len(der):
        if izq[i] <= der[j]:
            resultado.append(izq[i])
            i += 1
        else:
            resultado.append(der[j])
            j += 1

    resultado.extend(izq[i:])
    resultado.extend(der[j:])

    return resultado

lista = [7, 3, 9, 1, 5, 2]

ordenada = merge_sort(lista)

print("Lista original:", lista)
print("Lista ordenada:", ordenada)




