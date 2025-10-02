import math

def determinant_2x2(matrix):
    """Вычисление определителя для матрицы 2x2"""
    return matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]

def determinant_3x3(matrix):
    """Вычисление определителя для матрицы 3x3"""
    a, b, c = matrix[0]
    d, e, f = matrix[1]
    g, h, i = matrix[2]
    return a*(e*i - f*h) - b*(d*i - f*g) + c*(d*h - e*g)

def determinant(matrix):
    """Вычисление определителя для матрицы любого размера (рекурсивно)"""
    n = len(matrix)
    
    # Базовые случаи
    if n == 1:
        return matrix[0][0]
    elif n == 2:
        return determinant_2x2(matrix)
    elif n == 3:
        return determinant_3x3(matrix)
    
    # Рекурсивный случай для матриц большего размера
    det = 0
    for j in range(n):
        # Создаем минор
        minor = []
        for i in range(1, n):
            row = []
            for k in range(n):
                if k != j:
                    row.append(matrix[i][k])
            minor.append(row)
        
        # Рекурсивно вычисляем определитель минора
        sign = 1 if j % 2 == 0 else -1
        det += sign * matrix[0][j] * determinant(minor)
    
    return det

def solve_linear_system(coeff_matrix, const_vector):
    """Решение системы линейных уравнений методом Крамера"""
    n = len(coeff_matrix)
    
    # Проверяем, что матрица квадратная
    if n != len(coeff_matrix[0]):
        return None, "Матрица коэффициентов должна быть квадратной"
    
    # Проверяем, что размерности совпадают
    if n != len(const_vector):
        return None, "Размерность вектора констант не совпадает с размерностью матрицы"
    
    # Вычисляем определитель основной матрицы
    main_det = determinant(coeff_matrix)
    
    if main_det == 0:
        return None, "Система не имеет единственного решения (определитель равен 0)"
    
    # Решаем методом Крамера
    solutions = []
    for i in range(n):
        # Создаем матрицу с замененным i-тым столбцом
        modified_matrix = [row[:] for row in coeff_matrix]
        for j in range(n):
            modified_matrix[j][i] = const_vector[j]
        
        # Вычисляем определитель модифицированной матрицы
        mod_det = determinant(modified_matrix)
        
        # Находим решение для i-той переменной
        solutions.append(mod_det / main_det)
    
    return solutions, None

def matrix_multiply(A, B):
    """Умножение матриц A и B"""
    rows_A, cols_A = len(A), len(A[0])
    rows_B, cols_B = len(B), len(B[0])
    
    if cols_A != rows_B:
        return None, "Несовместимые размерности матриц для умножения"
    
    # Создаем результирующую матрицу
    result = [[0 for _ in range(cols_B)] for _ in range(rows_A)]
    
    # Выполняем умножение
    for i in range(rows_A):
        for j in range(cols_B):
            for k in range(cols_A):
                result[i][j] += A[i][k] * B[k][j]
    
    return result, None

def matrix_transpose(matrix):
    """Транспонирование матрицы"""
    rows, cols = len(matrix), len(matrix[0])
    return [[matrix[j][i] for j in range(rows)] for i in range(cols)]

def matrix_inverse_2x2(matrix):
    """Нахождение обратной матрицы для матрицы 2x2"""
    det = determinant_2x2(matrix)
    if det == 0:
        return None, "Матрица вырождена, обратной не существует"
    
    a, b = matrix[0]
    c, d = matrix[1]
    
    inverse = [
        [d/det, -b/det],
        [-c/det, a/det]
    ]
    
    return inverse, None

def matrix_inverse_3x3(matrix):
    """Нахождение обратной матрицы для матрицы 3x3"""
    det = determinant_3x3(matrix)
    if det == 0:
        return None, "Матрица вырождена, обратной не существует"
    
    a, b, c = matrix[0]
    d, e, f = matrix[1]
    g, h, i = matrix[2]
    
    # Вычисляем матрицу алгебраических дополнений
    adjugate = [
        [e*i - f*h, c*h - b*i, b*f - c*e],
        [f*g - d*i, a*i - c*g, c*d - a*f],
        [d*h - e*g, b*g - a*h, a*e - b*d]
    ]
    
    # Транспонируем (для присоединенной матрицы)
    adjugate = matrix_transpose(adjugate)
    
    # Делим на определитель
    inverse = [[adjugate[i][j] / det for j in range(3)] for i in range(3)]
    
    return inverse, None

def print_matrix(matrix, title="Матрица"):
    """Форматированный вывод матрицы"""
    print(f"\n{title}:")
    for row in matrix:
        print(" ".join(f"{elem:8.3f}" for elem in row))

def main():
    """Основная функция для демонстрации возможностей"""
    print("=" * 50)
    print("РЕШАТЕЛЬ МАТРИЦ")
    print("=" * 50)
    
    # Пример 1: Решение системы линейных уравнений
    print("\n1. РЕШЕНИЕ СИСТЕМЫ ЛИНЕЙНЫХ УРАВНЕНИЙ")
    print("Система:")
    print("2x +  y = 5")
    print(" x + 3y = 6")
    
    A = [[2, 1], [1, 3]]
    b = [5, 6]
    
    solutions, error = solve_linear_system(A, b)
    if error:
        print(f"Ошибка: {error}")
    else:
        print(f"Решение: x = {solutions[0]:.2f}, y = {solutions[1]:.2f}")
    
    # Пример 2: Вычисление определителя
    print("\n2. ВЫЧИСЛЕНИЕ ОПРЕДЕЛИТЕЛЯ")
    matrix_3x3 = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    print_matrix(matrix_3x3, "Матрица 3x3")
    det = determinant(matrix_3x3)
    print(f"Определитель: {det}")
    
    # Пример 3: Умножение матриц
    print("\n3. УМНОЖЕНИЕ МАТРИЦ")
    A = [[1, 2], [3, 4]]
    B = [[5, 6], [7, 8]]
    print_matrix(A, "Матрица A")
    print_matrix(B, "Матрица B")
    
    result, error = matrix_multiply(A, B)
    if error:
        print(f"Ошибка: {error}")
    else:
        print_matrix(result, "Результат умножения A×B")
    
    # Пример 4: Обратная матрица
    print("\n4. ОБРАТНАЯ МАТРИЦА")
    matrix = [[4, 7], [2, 6]]
    print_matrix(matrix, "Исходная матрица 2x2")
    
    inverse, error = matrix_inverse_2x2(matrix)
    if error:
        print(f"Ошибка: {error}")
    else:
        print_matrix(inverse, "Обратная матрица")
        
        # Проверка: умножение на обратную должно дать единичную матрицу
        check, _ = matrix_multiply(matrix, inverse)
        print_matrix(check, "Проверка: A×A⁻¹ (должна быть единичная матрица)")

if __name__ == "__main__":
    main()
