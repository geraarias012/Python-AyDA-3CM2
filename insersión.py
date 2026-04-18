lista = [9,8,7,6,5,4,3,2,1,0]
for p in range(len(lista)):
    aux = lista[p]
    j=p-1
    while j>=0 & aux < lista[j]:
        lista[j+1]=lista[j]
        j-=1
    lista[j+1] = aux
print(lista)