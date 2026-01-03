"""
Модуль для реализации циклического списка
"""

from node import Node


class CircularList:
    """Циклический список для представления многочлена"""
    
    def __init__(self):
        self.head = None
    
    def is_empty(self):
        """Проверка на пустоту списка"""
        return self.head is None
    
    def add_element(self, coefficient, degree):
        """Добавление элемента в циклический список"""
        if coefficient == 0:
            return
        
        new_node = Node(coefficient, degree)
        
        if self.head is None:
            self.head = new_node
            new_node.next = self.head  # Замыкаем в цикл
            return
        
        # Если новый элемент имеет большую степень, вставляем в начало
        if degree > self.head.degree:
            new_node.next = self.head
            # Находим последний элемент и обновляем его ссылку
            last = self.head
            while last.next != self.head:
                last = last.next
            last.next = new_node
            self.head = new_node
            return
        
        # Ищем место для вставки
        current = self.head
        while current.next != self.head and current.next.degree > degree:
            current = current.next
        
        # Если элемент с такой степенью уже существует
        if current.degree == degree:
            current.coefficient += coefficient
            if current.coefficient == 0:
                self.remove_element(degree)
        elif current.next != self.head and current.next.degree == degree:
            current.next.coefficient += coefficient
            if current.next.coefficient == 0:
                self.remove_element(degree)
        else:
            new_node.next = current.next
            current.next = new_node
    
    def remove_element(self, degree):
        """Удаление элемента по степени"""
        if self.head is None:
            return
        
        # Если удаляем единственный элемент
        if self.head.next == self.head and self.head.degree == degree:
            self.head = None
            return
        
        # Если удаляем голову
        if self.head.degree == degree:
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
            if current.next.degree == degree:
                current.next = current.next.next
                return
            current = current.next
    
    def display(self):
        """Вывод многочлена на экран"""
        if self.head is None:
            print("0")
            return
        
        terms = []
        current = self.head
        while True:
            coeff = current.coefficient
            deg = current.degree
            
            if coeff == 0:
                current = current.next
                if current == self.head:
                    break
                continue
            
            if deg == 0:
                terms.append(f"{coeff}")
            elif deg == 1:
                if coeff == 1:
                    terms.append("x")
                elif coeff == -1:
                    terms.append("-x")
                else:
                    terms.append(f"{coeff}x")
            else:
                if coeff == 1:
                    terms.append(f"x^{deg}")
                elif coeff == -1:
                    terms.append(f"-x^{deg}")
                else:
                    terms.append(f"{coeff}x^{deg}")
            
            current = current.next
            if current == self.head:
                break
        
        if not terms:
            print("0")
        else:
            result = " + ".join(terms).replace(" + -", " - ")
            print(result)
    
    def display_with_degrees(self):
        """Вывод многочлена с явным указанием степеней"""
        if self.head is None:
            print("Многочлен: 0")
            return
        
        print("Многочлен:")
        current = self.head
        while True:
            print(f"  Коэффициент: {current.coefficient}, Степень: {current.degree}")
            current = current.next
            if current == self.head:
                break

