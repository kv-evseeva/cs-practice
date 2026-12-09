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
