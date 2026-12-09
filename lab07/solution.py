import numpy as np

'''
Принимает плоский список измерений и количество значений в одной строке.
Возвращает таблицу, в каждой строке которой по width значений.
'''
def reshape_rows(values: list[float], width: int) -> list[list[float]]:
    if len(values) % width != 0:
        return []
    arr = np.asarray(values, dtype=float).reshape(-1, width)
    return arr.tolist()


'''
Принимает таблицу, список индексов строк и список индексов столбцов.
Возвращает участок таблицы, состоящий из строк rows и столбцов columns
в указанном порядке.
'''
def block(matrix: list[list[float]], rows: list[int], columns: list[int]) -> list[list[float]]:
    if not matrix:
        return []
    matr = np.asarray(matrix, dtype=float)
    return matr[np.ix_(rows, columns)].tolist()


'''
Принимает таблицу.
Возвращает список средних значений по каждому столбцу
(округление до 6 знаков).
'''
def column_means(matrix: list[list[float]]) -> list[float]:
    if not matrix:
        return []
    matr = np.asarray(matrix)
    return np.round(np.mean(matr, axis=0), 6).tolist()


'''
Принимает матрицу и индекс столбца.
Возвращает "размах значений в столбце", т.е. разницу между
наибольшим и наименьшим значениями (округление до 6 знаков).
'''
def column_range(matrix: list[list[float]], column: int) -> float:
    if not matrix:
        return 0.0
    matr = np.asarray(matrix, dtype=float)
    val_range = np.max(matr[:, column]) - np.min(matr[:, column])
    return np.round(val_range, 6)


if __name__ == '__main__':
    print('-> Проверка на обычных значениях:')
    data = [12, 14.5, 11, 13, 15.5, 10.5]
    print(reshape_rows(data, 3))  # [[12.0, 14.5, 11.0], [13.0, 15.5, 10.5]]
    print(reshape_rows(data, 4))  # []
    matr1 = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    print(block(matr1, [0, 2], [1, 2]))  # [[2.0, 3.0], [8.0, 9.0]]
    matr2 = [[1, 2], [3, 4], [5, 6]]
    print(column_means(matr2))  # [3.0, 4.0]
    matr3 = [[1, 2], [5, 7]]
    print(column_range(matr3, 1))  # 5.0

    print('-> Проверка на пустых значениях:')
    print(reshape_rows([], 1))  # []
    print(block([], [], []))  # []
    print(column_means([]))  # []
    print(column_range([], 0))  # 0.0
