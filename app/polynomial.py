"""
Модуль для работы с многочленами
"""

from app.linear_list import LinearList


def add_polynomials(poly1, poly2):
    """
    Сложение двух многочленов
    Возвращает новый многочлен - сумму poly1 и poly2
    
    Args:
        poly1: Первый многочлен (LinearList)
        poly2: Второй многочлен (LinearList)
    
    Returns:
        LinearList: Результирующий многочлен
    """
    result = LinearList()
    
    # Добавляем элементы из первого многочлена
    current = poly1.head
    while current is not None:
        result.add_element(current.coefficient, current.degree)
        current = current.next
    
    # Добавляем элементы из второго многочлена
    current = poly2.head
    while current is not None:
        result.add_element(current.coefficient, current.degree)
        current = current.next
    
    return result

