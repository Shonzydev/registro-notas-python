notas = []

numero_estudiantes = int(input('Cuantos estudiantes ingresara?: '))

for indice in range(numero_estudiantes):
    print(f'Proporciona el nombre y nota de estudiante {indice+1}')
    nombre = input('Nombre de estudiante: ')
    calificacion = float(input('Nota de estudiante: '))
    union = {'Nombre': nombre, 'Nota': calificacion}
    notas.append(union)
    
print('\n---Lista Completa---')

for nota in notas:
    print(f'{nota.get('Nombre')} - {nota.get('Nota')}')
   
suma_notas = 0
for nota in notas:
    suma_notas += nota.get('Nota')

promedio = suma_notas/numero_estudiantes

print(f'Promedio: {promedio}')

print('---Aprobado---')
for nota in notas:
    if nota.get('Nota') >= 11:
        print(f'{nota.get('Nombre')}')
   