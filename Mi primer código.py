## mi primer comentario
'''
mi primer comemtario por bloque 
'''
'''a=0
b = 1
while a<100:
    print(a)
    a, b = b, a+b'''
    
'''cadena = 'abcdefghijklm'
a=0
while a<len(cadena):
    print(cadena[a])
    a+=1'''
    
'''var = int(input("Introduce tu edad: "))
if var < 18:
    print("Eres menor de edad")
else:
    print("Eres mayor de edad")'''
    
'''   ciudades = ['Zacatecas','Sinaloa','Durango','Sonora']
print('Ciudades de México:')

for x in ciudades:
    print('Ciudad: ' + x)

print('\n')  '''

'''for x in range(1,100):
    print(x)'''
    
##users = {'Hans' : 'active', 'Éléonore' : 'inactive', '你好' : 'active'}
##user = {'Hans', 'Éléonore', '你好'}
'''for user, status in users.copy().items():
    if status == 'inactive':
        del users[user]
print(user)'''

'''active_user = {}
for user, status in users.copy().items():
    if status == 'active':
        active_use[user]=status
print(active_user)
print(users)'''

'''tabla = int(input("Que tabla necesitas: "))
for i in range(1,11):
    print(tabla," * ",i," = ", i*tabla)'''

'''for x in range(1,11):
    print("La tabla del ", x, " es:")
    for y in range(1,11):
        print(x," * ",y," = ", x*y)'''

'''datos = [9,8,7,6,5,4,3,2,1]

for i in range(1,len(datos)):
    for j in range(len(datos)-1):
        if datos[i]<datos[j]:
            aux = datos[i]
            datos[i]=datos[j]
            datos[j]=aux
print(datos)'''

'''def fib(n):
    a, b = 0, 1
    while a<n:
        print(a, end=' ')
        a, b = b, a+b
    print()
fib(15)
f100 = fib(100)
f100'''

'''def fib2(n):
    result = []
    a, b = 0, 1
    while a<n:
        result.append(a)
        a, b = b, a+b
    return result
    print()
f100 = fib2(100)
print (f100)'''

'''def fib_r(n):
    if n<2:
        return n
    else:
        return fib_r(n-1) + fib_r(n-2)
print(fib_r(4))'''


