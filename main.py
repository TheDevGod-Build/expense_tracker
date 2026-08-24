import csv
import datetime as dt
import os

def main():
    if not os.path.exists('data.csv'):
        with open('data.csv', 'w', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(["ID","Year", "Month", "Day", "Item", "Amount"])
    dt._DateTime__getstate = lambda self: (self.year, self.strftime("%B"), self.day)
    year_month_now = dt._DateTime__getstate(dt.datetime.now())
    while  True:
            print(f"""Welcome to Expense Tracker
                    It is {year_month_now[2]} {year_month_now[1]} of {year_month_now[0]}.
                    What do you want to do?
                    1. Add item
                    2. List items
                    3. List summary
                    4. Delete item
                    5. List summary time
                    6. Update item
                    7. Exit""")
            input_choice = input("Enter your choice(1-7): ")
            if input_choice == "1":
                add_item(year_month_now)
            elif input_choice == "2":
                list_items()
            elif input_choice == "3":
                list_summary()
            elif input_choice == "4":
                delete_item()
            elif input_choice == "5":
                list_summary_time()
            elif input_choice == "6":
                update_item()
            elif input_choice == "7":
                print("Thank you for using Expense Tracker!")
                break
            else:
                print("Invalid choice. Please try again.")
def add_item(year_month_now):
    if not os.path.exists('data.csv'):
        print("No data found.")
        return
    else:
        item = input("Enter the item name: ")
        try:
            amount = float(input("Enter the amount spent: "))
        except ValueError:
            print("Invalid input. Please enter a valid amount.")
            return
        with open('data.csv', 'a', newline='') as file:
            writer = csv.writer(file)
            writer.writerow([get_next_id(), year_month_now[0], year_month_now[1], year_month_now[2], item, amount])

def get_next_id():
    if not os.path.exists('data.csv'):
        return 1
    else:
        with open('data.csv', 'r') as file:
            reader = csv.reader(file)
            next(reader)
            ids = [int(row[0]) for row in reader if row]
            return max(ids, default=0) + 1  

def list_items():
    if not os.path.exists('data.csv'):
        print("No data found.")
        return
    else:
        with open('data.csv', 'r') as file:
            reader = csv.reader(file)
            for row in reader:
                print(row[0], row[1], row[2], row[3], row[4], row[5])

def list_summary():
    if not os.path.exists('data.csv'):
        print("No data found.")
        return
    else:
        total = 0
        with open('data.csv', 'r') as file:
            reader = csv.reader(file)
            next(reader)
            for row in reader:
                total += float(row[5])
        print(f"Total amount spent: {total:.2f}")


def delete_item():
    if not os.path.exists('data.csv'):
        print("No data found.")
        return
    else:
        remove_ID = input("Enter the item ID to delete: ")
        with open('data.csv', 'r') as file:
            reader = csv.reader(file)
            rows = list(reader)
            if not any(row[0] == remove_ID for row in rows):
                print(f"Item with ID '{remove_ID}' not found.")
                return
            else:
                with open('data.csv', 'w', newline='') as file:
                    writer = csv.writer(file)
                    for row in rows:
                        if row[0] != remove_ID:
                            writer.writerow(row)
                print(f"Item with ID '{remove_ID}' deleted successfully.")

def list_summary_time():
    if not os.path.exists('data.csv'):
        print("No data found.")
        return
    else:
        month_year_needed = input("Enter the month and year in the format YYYY-Month: ")
        with open('data.csv', 'r') as file:
            reader = csv.reader(file)
            next(reader)
            summary = {}
            for row in reader:
                year_month = f"{row[1]}-{row[2]}"
                if year_month not in summary:
                    summary[year_month] = 0.0
                try:
                    summary[year_month] += float(row[5])
                except (ValueError, IndexError):
                    continue

            if month_year_needed in summary:
                print(f"Year-Month: {month_year_needed}, Total Amount: {summary[month_year_needed]:.2f}")
            else:
                print("YYYY-Month not found in the data. Maybe recheck the format or time?")

def update_item():
    try:
        update_ID = input("Enter the item ID to update: ")
        new_item = input("Enter the new item name: ")
        new_amount = float(input("Enter the new amount spent: "))
    except ValueError:
        print("Invalid input. Please enter valid values.")
        return
    with open('data.csv', 'r') as file: 
        if not os.path.exists('data.csv'):
            print("No data found.")
            return
        else:
            with open('data.csv', 'r') as file:
                reader = csv.reader(file)
                rows = list(reader) 
                if not any(row[0] == update_ID for row in rows):
                    print(f"Item with ID '{update_ID}' not found.")
                    return
                else:
                    with open('data.csv', 'w', newline='') as file:
                        writer = csv.writer(file)
                        for row in rows:
                            if row[0] == update_ID:
                                writer.writerow([row[0], row[1], row[2], row[3], new_item, new_amount])
                            else:
                                writer.writerow(row)
                                        
if __name__ == "__main__":
    main()
