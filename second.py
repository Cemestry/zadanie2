import os
import sys

def count_files_and_folders(directory_path):
    """
    Подсчитывает количество файлов и папок в указанной директории
    """
    try:
        # Проверяем, существует ли указанный путь
        if not os.path.exists(directory_path):
            print(f"Ошибка: Путь '{directory_path}' не существует!")
            return
        
        # Проверяем, является ли путь директорией
        if not os.path.isdir(directory_path):
            print(f"Ошибка: '{directory_path}' не является директорией!")
            return
        
        # Инициализируем счетчики
        file_count = 0
        folder_count = 0
        
        # Проходим по всем элементам в директории
        for item in os.listdir(directory_path):
            item_path = os.path.join(directory_path, item)
            
            if os.path.isfile(item_path):
                file_count += 1
            elif os.path.isdir(item_path):
                folder_count += 1
        
        # Выводим результаты
        print(f"\nРезультаты для директории: {directory_path}")
        print(f"Количество файлов: {file_count}")
        print(f"Количество папок: {folder_count}")
        print(f"Всего элементов: {file_count + folder_count}")
        
    except PermissionError:
        print(f"Ошибка: Нет прав доступа к директории '{directory_path}'")
    except Exception as e:
        print(f"Произошла ошибка: {e}")

def main():
    """
    Основная функция скрипта
    """
    print("=== Счетчик файлов и папок ===")
    
    # Получаем путь от пользователя
    if len(sys.argv) > 1:
        # Если путь передан как аргумент командной строки
        directory_path = sys.argv[1]
    else:
        # Запрашиваем путь у пользователя
        directory_path = input("Введите путь к директории: ").strip()
    
    # Обрабатываем ввод пользователя (убираем кавычки если есть)
    directory_path = directory_path.strip('"\'')
    
    # Если путь пустой, используем текущую директорию
    if not directory_path:
        directory_path = "."
        print("Используется текущая директория")
    
    # Вызываем функцию подсчета
    count_files_and_folders(directory_path)

if __name__ == "__main__":
    main()