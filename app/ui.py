"""
Модуль для пользовательского интерфейса
"""

from app.linear_list import LinearList


def input_sequence():
    """
    Ввод последовательности символов с клавиатуры
    
    Returns:
        LinearList: Введенная последовательность
    """
    print("\n=== Ввод последовательности символов ===")
    sequence = LinearList()
    
    print("Введите символы последовательности.")
    print("Для завершения ввода нажмите Enter без ввода или введите пустую строку.")
    print("Можно вводить по одному символу или строку целиком.")
    
    while True:
        try:
            user_input = input("Введите символ(ы) (или Enter для завершения): ").strip()
            if not user_input:
                break
            
            # Если введена строка, добавляем каждый символ
            for char in user_input:
                sequence.add_element(char)
                print(f"Добавлен символ: '{char}'")
            
        except KeyboardInterrupt:
            print("\nВвод прерван.")
            break
    
    return sequence


def input_single_symbol():
    """
    Ввод одного символа
    
    Returns:
        str: Введенный символ или None
    """
    try:
        user_input = input("Введите символ: ").strip()
        if len(user_input) > 0:
            return user_input[0]  # Берем первый символ
        return None
    except (KeyboardInterrupt, EOFError):
        return None


def menu_add_remove(sequence, sequence_name):
    """
    Меню для добавления/удаления элементов
    
    Args:
        sequence: Список для редактирования
        sequence_name: Имя списка (для отображения)
    """
    while True:
        print(f"\n=== Работа с последовательностью {sequence_name} ===")
        print("1. Добавить символ в конец")
        print("2. Добавить символ на позицию")
        print("3. Удалить символ (первое вхождение)")
        print("4. Удалить символ по позиции")
        print("5. Показать последовательность")
        print("6. Вернуться в главное меню")
        
        choice = input("Выберите действие: ").strip()
        
        if choice == "1":
            symbol = input_single_symbol()
            if symbol:
                sequence.add_element(symbol)
                print(f"Символ '{symbol}' добавлен в конец.")
            else:
                print("Ошибка! Введите символ.")
        
        elif choice == "2":
            try:
                symbol = input_single_symbol()
                if not symbol:
                    print("Ошибка! Введите символ.")
                    continue
                position = int(input("Введите позицию (0 - начало): "))
                if position < 0:
                    print("Позиция должна быть неотрицательной!")
                    continue
                sequence.add_element_at_position(symbol, position)
                print(f"Символ '{symbol}' добавлен на позицию {position}.")
            except ValueError:
                print("Ошибка! Введите целое число.")
        
        elif choice == "3":
            symbol = input_single_symbol()
            if symbol:
                sequence.remove_element(symbol)
                print(f"Первое вхождение символа '{symbol}' удалено.")
            else:
                print("Ошибка! Введите символ.")
        
        elif choice == "4":
            try:
                position = int(input("Введите позицию для удаления: "))
                if position < 0:
                    print("Позиция должна быть неотрицательной!")
                    continue
                sequence.remove_at_position(position)
                print(f"Элемент на позиции {position} удален.")
            except ValueError:
                print("Ошибка! Введите целое число.")
        
        elif choice == "5":
            print(f"\nПоследовательность {sequence_name}:")
            sequence.display()
            sequence.display_detailed()
        
        elif choice == "6":
            break
        
        else:
            print("Неверный выбор!")
