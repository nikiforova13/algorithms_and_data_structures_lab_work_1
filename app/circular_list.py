"""
Модуль для реализации циклического списка
"""

from app.node import Node


class CircularList:
    """Циклический список для представления последовательности символов"""
    
    def __init__(self):
        self.head = None
    
    def is_empty(self):
        """Проверка на пустоту списка"""
        return self.head is None
    
    def add_element(self, data):
        """Добавление элемента в конец циклического списка"""
        new_node = Node(data)
        
        if self.head is None:
            self.head = new_node
            new_node.next = self.head  # Замыкаем в цикл
            return
        
        # Находим последний элемент
        last = self.head
        while last.next != self.head:
            last = last.next
        
        # Добавляем новый элемент в конец
        last.next = new_node
        new_node.next = self.head  # Замыкаем цикл
    
    def remove_element(self, data):
        """Удаление первого вхождения элемента"""
        if self.head is None:
            return
        
        # Если удаляем единственный элемент
        if self.head.next == self.head and self.head.data == data:
            self.head = None
            return
        
        # Если удаляем голову
        if self.head.data == data:
            # Находим последний элемент
            last = self.head
            while last.next != self.head:
                last = last.next
            self.head = self.head.next
            last.next = self.head
            return
        
        # Ищем элемент для удаления
        current = self.head
        while current.next != self.head:
            if current.next.data == data:
                current.next = current.next.next
                return
            current = current.next
    
    def display(self):
        """Вывод списка на экран"""
        if self.head is None:
            print("Список пуст")
            return
        
        elements = []
        current = self.head
        while True:
            elements.append(str(current.data))
            current = current.next
            if current == self.head:
                break
        
        print(" ".join(elements))
        print(f"Длина списка: {len(elements)}")
    
    def display_detailed(self):
        """Вывод списка с указанием позиций"""
        if self.head is None:
            print("Список пуст")
            return
        
        print("Список (циклический):")
        current = self.head
        position = 0
        while True:
            print(f"  Позиция {position}: '{current.data}'")
            current = current.next
            position += 1
            if current == self.head:
                break
