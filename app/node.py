"""
Модуль для определения узла списка
"""


class Node:
    """Узел списка для хранения элемента многочлена (коэффициент и степень)"""
    
    def __init__(self, coefficient, degree):
        self.coefficient = coefficient  # Коэффициент
        self.degree = degree  # Степень
        self.next = None  # Ссылка на следующий узел

