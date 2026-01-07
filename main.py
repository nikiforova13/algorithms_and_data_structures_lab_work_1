"""
Главный модуль программы
Лабораторная работа по алгоритмам и структурам данных
Вариант 3: Поиск символов, входящих по одному разу
Линейный односвязный список
"""

from app.sequence_operations import find_unique_symbols
from app.ui import input_sequence, menu_add_remove


def main():
    """Главная функция программы"""
    print("=" * 60)
    print("Лабораторная работа: Поиск уникальных символов")
    print("Вариант 3: Линейный односвязный список")
    print("=" * 60)
    
    original_sequence = None
    unique_sequence = None
    
    while True:
        print("\n" + "=" * 60)
        print("ГЛАВНОЕ МЕНЮ")
        print("=" * 60)
        print("1. Ввести последовательность символов")
        print("2. Добавить/удалить элемент в последовательность")
        print("3. Найти символы, входящие по одному разу")
        print("4. Показать все последовательности")
        print("5. Выход")
        
        choice = input("\nВыберите действие: ").strip()
        
        if choice == "1":
            original_sequence = input_sequence()
            print("\nИсходная последовательность:")
            original_sequence.display()
            original_sequence.display_detailed()
        
        elif choice == "2":
            if original_sequence is None:
                print("Сначала введите последовательность!")
            else:
                menu_add_remove(original_sequence, "исходная")
        
        elif choice == "3":
            if original_sequence is None:
                print("Сначала введите последовательность!")
            else:
                unique_sequence = find_unique_symbols(original_sequence)
                print("\n" + "=" * 60)
                print("РЕЗУЛЬТАТ")
                print("=" * 60)
                print("\nИсходная последовательность:")
                original_sequence.display()
                original_sequence.display_detailed()
                print("\nСимволы, входящие по одному разу:")
                if unique_sequence.is_empty():
                    print("Таких символов нет")
                else:
                    unique_sequence.display()
                    unique_sequence.display_detailed()
        
        elif choice == "4":
            print("\n" + "=" * 60)
            print("ВСЕ ПОСЛЕДОВАТЕЛЬНОСТИ")
            print("=" * 60)
            if original_sequence is not None:
                print("\nИсходная последовательность:")
                original_sequence.display()
                original_sequence.display_detailed()
            else:
                print("\nИсходная последовательность: не введена")
            
            if unique_sequence is not None:
                print("\nСимволы, входящие по одному разу:")
                if unique_sequence.is_empty():
                    print("Таких символов нет")
                else:
                    unique_sequence.display()
                    unique_sequence.display_detailed()
            else:
                print("\nРезультирующая последовательность: не вычислена")
        
        elif choice == "5":
            print("Выход из программы.")
            break
        
        else:
            print("Неверный выбор! Попробуйте снова.")


if __name__ == "__main__":
    main()
