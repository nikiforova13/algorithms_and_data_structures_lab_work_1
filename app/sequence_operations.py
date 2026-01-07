"""
Модуль для операций над последовательностями символов
"""

from app.linear_list import LinearList


def find_unique_symbols(sequence_list):
    """
    Находит символы, которые входят в последовательность по одному разу
    
    Args:
        sequence_list: Исходный список символов (LinearList)
    
    Returns:
        LinearList: Список символов, входящих по одному разу
    """
    result = LinearList()
    
    # Подсчитываем количество вхождений каждого символа
    current = sequence_list.head
    symbol_count = {}
    
    while current is not None:
        symbol = current.data
        symbol_count[symbol] = symbol_count.get(symbol, 0) + 1
        current = current.next
    
    # Добавляем в результат только символы, встречающиеся один раз
    # При этом сохраняем порядок первого вхождения
    seen = set()
    current = sequence_list.head
    while current is not None:
        symbol = current.data
        if symbol_count[symbol] == 1 and symbol not in seen:
            result.add_element(symbol)
            seen.add(symbol)
        current = current.next
    
    return result

