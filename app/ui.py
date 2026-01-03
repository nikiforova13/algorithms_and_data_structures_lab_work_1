"""
Модуль для пользовательского интерфейса
"""

from app.linear_list import LinearList


def input_polynomial(poly_name):
    """
    Ввод многочлена с клавиатуры
    
    Args:
        poly_name: Имя многочлена (для отображения)
    
    Returns:
        LinearList: Введенный многочлен
    """
    print(f"\n=== Ввод многочлена {poly_name} ===")
    poly = LinearList()
    
    print("Введите элементы многочлена (коэффициент и степень).")
    print("Для завершения ввода введите коэффициент 0 или нажмите Enter без ввода.")
    
    while True:
        try:
            coeff_input = input("Введите коэффициент (или Enter для завершения): ").strip()
            if not coeff_input:
                break
            
            coefficient = int(coeff_input)
            if coefficient == 0:
                break
            
            degree_input = input("Введите степень: ").strip()
            if not degree_input:
                print("Степень не может быть пустой!")
                continue
            
            degree = int(degree_input)
            
            if degree < 0:
                print("Степень должна быть неотрицательной!")
                continue
            
            poly.add_element(coefficient, degree)
            print(f"Добавлен элемент: {coefficient}x^{degree}")
            
        except ValueError:
            print("Ошибка! Введите целое число.")
        except KeyboardInterrupt:
            print("\nВвод прерван.")
            break
    
    return poly


def menu_add_remove(poly, poly_name):
    """
    Меню для добавления/удаления элементов
    
    Args:
        poly: Многочлен для редактирования
        poly_name: Имя многочлена (для отображения)
    """
    while True:
        print(f"\n=== Работа с многочленом {poly_name} ===")
        print("1. Добавить элемент")
        print("2. Удалить элемент")
        print("3. Показать многочлен")
        print("4. Вернуться в главное меню")
        
        choice = input("Выберите действие: ").strip()
        
        if choice == "1":
            try:
                coefficient = int(input("Введите коэффициент: "))
                degree = int(input("Введите степень: "))
                if degree < 0:
                    print("Степень должна быть неотрицательной!")
                    continue
                poly.add_element(coefficient, degree)
                print(f"Элемент {coefficient}x^{degree} добавлен.")
            except ValueError:
                print("Ошибка! Введите целое число.")
        
        elif choice == "2":
            try:
                degree = int(input("Введите степень элемента для удаления: "))
                poly.remove_element(degree)
                print(f"Элемент со степенью {degree} удален.")
            except ValueError:
                print("Ошибка! Введите целое число.")
        
        elif choice == "3":
            print(f"\nМногочлен {poly_name}:")
            poly.display()
            poly.display_with_degrees()
        
        elif choice == "4":
            break
        
        else:
            print("Неверный выбор!")

