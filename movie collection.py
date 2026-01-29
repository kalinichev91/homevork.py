import datetime

def save_entry(date, mood, description):
    with open('mood_diary.txt', 'a') as file:
        file.write(f"[{date}] Настроение: {mood}/5\n{description}\n\n")

def get_entries():
    entries = []
    try:
        with open('mood_diary.txt', 'r') as file:
            content = file.read().strip()
            if content:
                entry_strings = content.split("\n\n")
                for entry in entry_strings:
                    date_line, mood_line, description_line = entry.strip().split("\n", 2)
                    date = date_line.split("[")[1].split("]")[0]
                    mood = int(mood_line.split(": ")[1].split("/")[0])
                    description = description_line.strip()
                    entries.append((date, mood, description))
    except FileNotFoundError:
        pass
    return entries

def weekly_statistics(entries):
    today = datetime.date.today()
    week_entries = [entry for entry in entries if (today - datetime.datetime.strptime(entry[0], "%Y-%m-%d").date()).days < 7]
    if week_entries:
        avg_mood = sum(entry[1] for entry in week_entries) / len(week_entries)
        happiest_day = max(week_entries, key=lambda x: x[1])
        return avg_mood, happiest_day[0], happiest_day[1]
    return None, None, None

def main():
    print("=== ДНЕВНИК НАСТРОЕНИЯ ===")
    
    while True:
        date_input = input("Введите дату (Enter для сегодня): ")
        if not date_input:
            date = datetime.date.today().strftime("%Y-%m-%d")
        else:
            date = date_input
        
        mood = int(input("Настроение (1-5): "))
        description = input("Опишите день: ")

        save_entry(date, mood, description)
        print("Запись сохранена!")

        continue_input = input("Хотите добавить еще запись? (да/нет): ").strip().lower()
        if continue_input != 'да':
            break
    
    entries = get_entries()
    avg_mood, happiest_day, happiest_mood = weekly_statistics(entries)

    if avg_mood is not None:
        print("\nСтатистика за неделю:")
        print(f"Среднее настроение: {avg_mood:.1f}")
        print(f"Самый счастливый день: {happiest_day} ({happiest_mood}/5)")
    else:
        print("\nНе найдено записей за последнюю неделю.")

if __name__ == "__main__":
    main()