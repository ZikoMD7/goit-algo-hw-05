import sys
import os

def parse_log_line(line: str) -> dict:

    #Розкладаємо рядок на 4 складові: дата, час, рівень,інформація

    list_line_data = line.strip().split(" ",3)
    if len(list_line_data) < 4:
         raise ValueError(f"Invalid log line format: {line}")
    date,time,lvl,massage = list_line_data
     
    return { 'date':date,
             'time':time,
             'lvl':lvl,
             'msg':massage
            }

def load_logs(file_path: str) -> list:
    #Зчитування інформації з файлу
    lst=[]

    if not os.path.exists(file_path):  
        raise FileNotFoundError(f"Log file not found: {file_path}")

    with open(file_path,'r',encoding='utf-8') as file:
        for line in file:
            if line.strip():
                try:
                    lst.append(parse_log_line(line))
                except ValueError as e:  # Якщо рядок некоректний
                    print(f"Invalid line: {e}")
    return lst

def filter_logs_by_level(logs: list, lvl: str) -> list:
    return list(filter(lambda log:log['lvl']==lvl.upper(),logs)) #в список збираємо ті словники які задовільняють рівню

def count_logs_by_level(logs: list) -> dict:
    #Рахує кіл-сть кожного рівня
    counts = {}
    for log in logs:
        counts[log['lvl']]=counts.get(log['lvl'],0)+1
    return counts

def display_log_counts(counts: dict):
    #Візуалізація
    
    print("\nLevel log | count")
    print("----------|------")
    for lvl,count in counts.items():
        print(f'{lvl : <9} | {count}')

def main():
    if len(sys.argv) < 2:
        print("Usage: python main.py <logfile_path> [log_level]")
        sys.exit(1)
    file=sys.argv[1]
    try:
        logs = load_logs(file)
    except (FileNotFoundError, PermissionError) as e:
        print(f"Problem with file: {e}")
        sys.exit(1)
    display_log_counts(count_logs_by_level(logs))
    level_filter = sys.argv[2] if len(sys.argv) > 2 else None
    if level_filter:
        filter_list=[]
        filter_list=filter_logs_by_level(logs,level_filter)
        for i in filter_list:
            print(f"{i.get('date')} {i.get('time')} ----- {i.get('msg')}")
        

if __name__ == "__main__":
    main()