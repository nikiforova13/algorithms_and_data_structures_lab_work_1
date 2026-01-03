"""
Главный модуль программы
Лабораторная работа по алгоритмам и структурам данных
Вариант 4: Сложение многочленов
Линейный односвязный список
"""

from app.polynomial import add_polynomials
from app.ui import input_polynomial, menu_add_remove


def main():
    """Главная функция программы"""
    print("=" * 60)
    print("Лабораторная работа: Сложение многочленов")
    print("Вариант 4: Линейный односвязный список")
    print("=" * 60)
    
    poly_q = None
    poly_r = None
    poly_p = None
    
    while True:
        print("\n" + "=" * 60)
        print("ГЛАВНОЕ МЕНЮ")
        print("=" * 60)
        print("1. Ввести многочлен q")
        print("2. Ввести многочлен r")
        print("3. Добавить/удалить элемент в многочлен q")
        print("4. Добавить/удалить элемент в многочлен r")
        print("5. Вычислить сумму многочленов (p = q + r)")
        print("6. Показать все многочлены")
        print("7. Выход")
        
        choice = input("\nВыберите действие: ").strip()
        
        if choice == "1":
            poly_q = input_polynomial("q")
            print("\nМногочлен q:")
            poly_q.display()
            poly_q.display_with_degrees()
        
        elif choice == "2":
            poly_r = input_polynomial("r")
            print("\nМногочлен r:")
            poly_r.display()
            poly_r.display_with_degrees()
        
        elif choice == "3":
            if poly_q is None:
                print("Сначала введите многочлен q!")
            else:
                menu_add_remove(poly_q, "q")
        
        elif choice == "4":
            if poly_r is None:
                print("Сначала введите многочлен r!")
            else:
                menu_add_remove(poly_r, "r")
        
        elif choice == "5":
            if poly_q is None or poly_r is None:
                print("Сначала введите оба многочлена q и r!")
            else:
                poly_p = add_polynomials(poly_q, poly_r)
                print("\n" + "=" * 60)
                print("РЕЗУЛЬТАТ СЛОЖЕНИЯ")
                print("=" * 60)
                print("\nИсходный многочлен q:")
                poly_q.display()
                poly_q.display_with_degrees()
                print("\nИсходный многочлен r:")
                poly_r.display()
                poly_r.display_with_degrees()
                print("\nРезультирующий многочлен p = q + r:")
                poly_p.display()
                poly_p.display_with_degrees()
        
        elif choice == "6":
            print("\n" + "=" * 60)
            print("ВСЕ МНОГОЧЛЕНЫ")
            print("=" * 60)
            if poly_q is not None:
                print("\nМногочлен q:")
                poly_q.display()
                poly_q.display_with_degrees()
            else:
                print("\nМногочлен q: не введен")
            
            if poly_r is not None:
                print("\nМногочлен r:")
                poly_r.display()
                poly_r.display_with_degrees()
            else:
                print("\nМногочлен r: не введен")
            
            if poly_p is not None:
                print("\nМногочлен p (результат):")
                poly_p.display()
                poly_p.display_with_degrees()
            else:
                print("\nМногочлен p: не вычислен")
        
        elif choice == "7":
            print("Выход из программы.")
            break
        
        else:
            print("Неверный выбор! Попробуйте снова.")


if __name__ == "__main__":
    main()

