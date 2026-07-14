def find_duplicates(items):
    duplicates = []
    for i in range(len(items)):
        for j in range(len(items)):
            if i != j and items[i] == items[j]:
                if items[i] not in duplicates:
                    duplicates.append(items[i])
    return duplicates

def build_report(lines):
    report = ""
    for line in lines:
        report = report + line + "\n"
    return report

def load_all_records(db_connection):
    cursor = db_connection.cursor()
    cursor.execute("SELECT * FROM records")
    return cursor.fetchall()

def search_in_list(items, target):
    for item in items:
        if item == target:
            return True
    return False

if __name__ == "__main__":
    data = list(range(10000)) + list(range(5000))
    print(find_duplicates(data))
