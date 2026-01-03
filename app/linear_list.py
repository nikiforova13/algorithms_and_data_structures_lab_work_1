"""
Модуль для реализации линейного односвязного списка
"""

from app.node import Node


class LinearList:
    """Линейный односвязный список для представления многочлена"""
    
    def __init__(self):
        self.head = None
    
    def is_empty(self):
        """Проверка на пустоту списка"""
        return self.head is None
    
    def add_element(self, coefficient, degree):
        """
        Добавление элемента в список
        Если коэффициент равен 0, элемент не добавляется
        """
        if coefficient == 0:
            return
        
        new_node = Node(coefficient, degree)
        
        # Если список пуст
        if self.head is None:
            self.head = new_node
            return
        
        # Если новый элемент имеет большую степень, вставляем в начало
        if degree > self.head.degree:
            new_node.next = self.head
            self.head = new_node
            return
        
        # Ищем место для вставки (список отсортирован по убыванию степени)
        current = self.head
        while current.next is not None and current.next.degree > degree:
            current = current.next
        
        # Если элемент с такой степенью уже существует, складываем коэффициенты
        if current.degree == degree:
            current.coefficient += coefficient
            if current.coefficient == 0:
                self.remove_element(degree)
        elif current.next is not None and current.next.degree == degree:
            current.next.coefficient += coefficient
            if current.next.coefficient == 0:
                self.remove_element(degree)
        else:
            # Вставляем новый узел
            new_node.next = current.next
            current.next = new_node
    
    def remove_element(self, degree):
        """Удаление элемента по степени"""
        if self.head is None:
            return
        
        # Если удаляем голову
        if self.head.degree == degree:
            self.head = self.head.next
            return
        
        # Ищем элемент для удаления
        current = self.head
        while current.next is not None:
            if current.next.degree == degree:
                current.next = current.next.next
                return
            current = current.next
    
    def display(self):
        """Вывод многочлена на экран с указанием степеней"""
        if self.head is None:
            print("0")
            return
        
        terms = []
        current = self.head
        while current is not None:
            coeff = current.coefficient
            deg = current.degree
            
            if coeff == 0:
                current = current.next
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
        
        if not terms:
            print("0")
        else:
            result = " + ".join(terms).replace(" + -", " - ")
            print(result)
    
    def display_with_degrees(self):
        """Вывод многочлена с явным указанием степеней каждого элемента"""
        if self.head is None:
            print("Многочлен: 0")
            return
        
        print("Многочлен:")
        current = self.head
        while current is not None:
            print(f"  Коэффициент: {current.coefficient}, Степень: {current.degree}")
            current = current.next
    
    def to_list(self):
        """Преобразование списка в обычный список для удобства работы"""
        result = []
        current = self.head
        while current is not None:
            result.append((current.coefficient, current.degree))
            current = current.next
        return result
    
    def copy(self):
        """Создание копии списка"""
        new_list = LinearList()
        current = self.head
        while current is not None:
            new_list.add_element(current.coefficient, current.degree)
            current = current.next
        return new_list

