import argparse
import csv
import os
import sys
from tabulate import tabulate
from reports import REPORT_TYPES

def get_csv_files(paths):
    """Собирает все пути к csv файлам из переданных аргументов."""
    valid_files = []
    for path in paths:
        if os.path.isdir(path):
            for file in os.listdir(path):
                if file.endswith('.csv'):
                    valid_files.append(os.path.join(path, file))
        elif os.path.isfile(path) and path.endswith('.csv'):
            valid_files.append(path)
    return valid_files

def main():
    parser = argparse.ArgumentParser(description="Обработка отчетов по подготовке к экзаменам.")
    parser.add_argument("--files", nargs="+", required=True, help="Пути к файлам или папкам")
    parser.add_argument("--report", required=True, choices=REPORT_TYPES.keys(), 
                        help="Тип отчета")

    args = parser.parse_args()
    
    file_paths = get_csv_files(args.files)
    
    if not file_paths:
        print("Ошибка: CSV файлы не найдены по указанным путям.")
        sys.exit(1)

    files_data = {}
    for path in file_paths:
        try:
            with open(path, mode='r', encoding='utf-8') as f:
                reader = list(csv.DictReader(f))
                if reader:
                    file_name = os.path.basename(path)
                    files_data[file_name] = reader
        except Exception as e:
            print(f"Ошибка при чтении {path}: {e}")

    if not files_data:
        print("Нет данных для обработки.")
        return

    report_func = REPORT_TYPES[args.report]
    
    for file_name, data in files_data.items():
        print(f"\nОтчет по файлу: {file_name}")
        table_data, headers = report_func(data)
        
        if table_data:
            print(tabulate(table_data, headers=headers, tablefmt="grid"))
        else:
            print("В файле нет корректных данных.")

if __name__ == "__main__":
    main()