import numpy as np

# Задание №1
hours = np.arange(0, 22, 3)
print('\nМассив hours:')
print(hours, hours.dtype, hours.shape, hours.ndim, hours.size)

line = np.linspace(0, 1, 5)
print('\nМассив line:')
print(line, line.dtype, line.shape, line.ndim, line.size)

zeros = np.zeros(6, dtype=int)
print('\nВектор zeros:')
print(zeros, zeros.dtype, zeros.shape, zeros.ndim, zeros.size)

unknown_table = np.full((2, 3), -1)
print('\nМатрица unknown_table:')
print(unknown_table, unknown_table.dtype, unknown_table.shape, unknown_table.ndim, unknown_table.size)

identity = np.identity(3)
print('\nМатрица identity:')
print(identity, identity.dtype, identity.shape, identity.ndim, identity.size)

'''
Свойства массивов NumPy:
1) dtype - тип элементов массива
2) shape - кортеж размеров по каждому измерению
3) ndim - число измерений массива (число осей)
4) size - общее количество элементов
'''

# Задание №2
print(f'Массив hours: {hours}')

print('Третий элемент:', hours[2])
print('Последний элемент:', hours[-1])
print('Элементы с индексами 2–5:', hours[2:6])
print('Каждый второй элемент:', hours[1::2])
print('Массив в обратном порядке:', hours[::-1])

# Задание №3
temperatures = np.array([
    [12, 14, 13, 15],
    [11, 13, 16, 17],
    [10, 12, 15, 18],
])

print('\nМассив temperatures:')
print(temperatures)
print('Форма:', temperatures.shape)
print('Число измерений:', temperatures.ndim)
print('Число элементов:', temperatures.size)
print('Значение из второй строки и третьего столбца:', temperatures[1, 2])
print('Первая строка:', temperatures[0, :])
print('Последний столбец:', temperatures[:, -1])
print('Первые две строки без первого столбца:', temperatures[:2, 1:], sep='\n')
print('Центральный фрагмент 2x2:', temperatures[:2, 1:3], sep='\n')

# Задание №4
matrix = np.arange(1, 26).reshape(5, 5)

print('\nМассив matrix:')
print(matrix)

slice1 = matrix[:3, :]
print('Первые три строки:', slice1, sep='\n')
print('Форма:', slice1.shape)

slice2 = matrix[-2:, :]
print('Последние две строки:', slice2, sep='\n')
print('Форма:', slice2.shape)

slice3 = matrix[:, :2]
print('Первые два столбца:', slice3, sep='\n')
print('Форма:', slice3.shape)

slice4 = matrix[1:4, 2:5]
print('Фрагмент из строк с индексами 1–3 и столбцов 2–4:', slice4, sep='\n')
print('Форма:', slice4.shape)

slice5 = matrix[-2:, -2:]
print('Угловой блок 2x2 в правом нижнем углу:', slice5, sep='\n')
print('Форма:', slice5.shape)

# Задание №5
# Примеры (начало)
vector = np.array([10, 20, 30, 40, 50])
print('Изначальный вектор:', vector)
vector[1:4] = 0
print('Измененный вектор:', vector)

small_matrix = np.arange(1, 10).reshape(3, 3)
print('Изначальная матрица:', small_matrix, sep='\n')
small_matrix[0, :] = -1
print('Первое изменение:', small_matrix, sep='\n')
small_matrix[1:, 1:] = 9
print('Второе изменение:', small_matrix, sep='\n')
# Примеры (конец)

changed_hours = hours.copy()
changed_hours[2:5] = 99
changed_hours[::2] = -1
print('Массив changed_hours:', changed_hours, sep='\n')
print('Массив hours:', hours, sep='\n')

'''
Функция .copy() нужна для создания независимой копии массива.
Если просто присвоить changed_hours = hours, то изменения в changed_hours
затронули бы и hours, так как обе переменные ссылались бы на один и тот же
массив в памяти.
'''

changed_matrix = matrix.copy()
changed_matrix[1, :] = 0
changed_matrix[:, -1] = -1
changed_matrix[1:4, 1:4] = 100
print('Итоговая матрица changed_matrix:', changed_matrix, sep='\n')
print('Исходная матрица matrix:', matrix, sep='\n')

# Задание №6
numbers = np.arange(12)
print('\nМассив numbers:')
print(numbers)
print('Форма:', numbers.shape)
table = numbers.reshape(3, 4)
print('\nТаблица table:')
print(table)
print('Форма:', table.shape)
transposed = table.T
print('\nТаблица transposed:')
print(transposed)
print('Форма:', transposed.shape)

'''
Функция reshape(3, 4) работает, поскольку в массиве numbers 12 элементов и его можно перестроить в форму (3, 4), которая требует 12 элементов.
Для reshape(5, 3) такого сделать нельзя, вызовется ошибка. Форма (5, 3) требует 15 элементов, а исходный массив содержит всего 12.
'''
