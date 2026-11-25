import numpy as np

'''
Принимает плоский список измерений и количество значений в одной строке.
Возвращает таблицу, в каждой строке которой по width значений.
'''
def reshape_rows(values: list[float], width: int) -> list[list[float]]:
    pass


'''
Принимает таблицу, список индексов строк и список индексов столбцов.
Возвращает участок таблицы, состоящий из строк rows и столбцов columns
в указанном порядке.
'''
def block(matrix: list[list[float]], rows: list[int], columns: list[int]) -> list[list[float]]:
    pass


'''
Принимает таблицу.
Возвращает список средних значений по каджому столбцу
(округление до 6 знаков).
'''
def column_means(matrix: list[list[float]]) -> list[float]:
    pass


'''
Принимает матрицу и индекс столбца.
Возвращает "размах значений в столбце", т.е. разницу между
наибольшим и наименьшим значениями (округление до 6 знаков).
'''
def column_range(matrix: list[list[float]], column: int) -> float:
    pass


if __name__ == '__main__':
    pass
