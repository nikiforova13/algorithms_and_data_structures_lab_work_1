"""
Модуль для реализации линейного односвязного списка
"""

from app.node import Node


class LinearList:
    """Линейный односвязный список для представления последовательности символов"""
    
    def __init__(self):
        self.head = None  # Голова списка
    
    def is_empty(self):
        """Проверка на пустоту списка"""
        return self.head is None
    
    def add_element(self, data):
        """
        Добавление элемента в конец списка
        """
        new_node = Node(data)
        
        # Если список пуст
        if self.head is None:
            self.head = new_node
            return
        
        # Находим последний элемент
        current = self.head
        while current.next is not None:
            current = current.next
        
        # Добавляем новый элемент в конец
        current.next = new_node
    
    def add_element_at_position(self, data, position):
        """
        Добавление элемента на определенную позицию (0 - начало)
        """
        new_node = Node(data)
        
        if position == 0:
            new_node.next = self.head
            self.head = new_node
            return
        
        current = self.head
        for i in range(position - 1):
            if current is None:
                return
            current = current.next
        
        if current is not None:
            new_node.next = current.next
            current.next = new_node
    
    def remove_element(self, data):
        """Удаление первого вхождения элемента"""
        if self.head is None:
            return
        
        # Если удаляем голову
        if self.head.data == data:
            self.head = self.head.next
            return
        
        # Ищем элемент для удаления
        current = self.head
        while current.next is not None:
            if current.next.data == data:
                current.next = current.next.next
                return
            current = current.next
    
    def remove_at_position(self, position):
        """Удаление элемента по позиции"""
        if self.head is None:
            return
        
        if position == 0:
            self.head = self.head.next
            return
        
        current = self.head
        for i in range(position - 1):
            if current is None or current.next is None:
                return
            current = current.next
        
        if current.next is not None:
            current.next = current.next.next
    
    def display(self):
        """Вывод списка на экран"""
        if self.head is None:
            print("Список пуст")
            return
        
        elements = []
        current = self.head
        while current is not None:
            elements.append(str(current.data))
            current = current.next
        
        print(" ".join(elements))
        print(f"Длина списка: {len(elements)}")
    
    def display_detailed(self):
        """Вывод списка с указанием позиций"""
        if self.head is None:
            print("Список пуст")
            return
        
        print("Список:")
        current = self.head
        position = 0
        while current is not None:
            print(f"  Позиция {position}: '{current.data}'")
            current = current.next
            position += 1
    
    def to_list(self):
        """Преобразование списка в обычный список"""
        result = []
        current = self.head
        while current is not None:
            result.append(current.data)
            current = current.next
        return result
    
    def count_occurrences(self, data):
        """Подсчет количества вхождений элемента"""
        count = 0
        current = self.head
        while current is not None:
            if current.data == data:
                count += 1
            current = current.next
        return count
    
    def get_length(self):
        """Получение длины списка"""
        count = 0
        current = self.head
        while current is not None:
            count += 1
            current = current.next
        return count
