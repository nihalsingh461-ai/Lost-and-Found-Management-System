# Course: 2026CSAE100 - Computational Thinking and Programming
# Project: Campus Lost and Found Management System

LOST_FILE = "lost_items.txt"
FOUND_FILE = "found_items.txt"


def setup_files():
    # Create the files if they are not already present
    try:
        f = open(LOST_FILE, "r")
        f.close()
    except FileNotFoundError:
        f = open(LOST_FILE, "w")
        f.close()

    try:
        f = open(FOUND_FILE, "r")
        f.close()
    except FileNotFoundError:
        f = open(FOUND_FILE, "w")
        f.close()


def load_records(filename):
    records = []

    f = open(filename, "r")
    lines = f.readlines()
    f.close()

    for line in lines:
        line = line.strip()

        if line == "":
            continue

        parts = line.split("|")

        # Each record must contain 9 values
        if len(parts) != 9:
            continue

        record = {
            "id": parts[0],
            "item": parts[1],
            "category": parts[2],
            "location": parts[3],
            "date": parts[4],
            "description": parts[5],
            "name": parts[6],
            "contact": parts[7],
            "status": parts[8]
        }

        records.append(record)

    return records


def save_record(filename, record):
    # Add one record at the end of the text file
    f = open(filename, "a")

    line = (
        record["id"] + "|" +
        record["item"] + "|" +
        record["category"] + "|" +
        record["location"] + "|" +
        record["date"] + "|" +
        record["description"] + "|" +
        record["name"] + "|" +
        record["contact"] + "|" +
        record["status"] + "\n"
    )

    f.write(line)
    f.close()


def report_item(item_type):
    print("\n--- Report", item_type.upper(), "Item ---")

    item = input("Enter item name: ").strip()
    category = input("Enter category: ").strip()
    location = input("Enter location: ").strip()
    date = input("Enter date (DD-MM-YYYY): ").strip()
    description = input("Enter description: ").strip()
    name = input("Enter your name: ").strip()
    contact = input("Enter your contact number (10 digits): ").strip()

    if item == "" or category == "" or location == "" or date == "" or name == "":
        print("Error: Please fill all the main fields.")
        return

    if not contact.isdigit() or len(contact) != 10:
        print("Error: Contact number must contain exactly 10 digits.")
        return

    # The vertical bar separates values in our text file
    item = item.replace("|", " ")
    category = category.replace("|", " ")
    location = location.replace("|", " ")
    date = date.replace("|", " ")
    description = description.replace("|", " ")
    name = name.replace("|", " ")

    if item_type == "lost":
        filename = LOST_FILE
    else:
        filename = FOUND_FILE

    records = load_records(filename)
    new_id = str(len(records) + 1)

    record = {
        "id": new_id,
        "item": item,
        "category": category,
        "location": location,
        "date": date,
        "description": description,
        "name": name,
        "contact": contact,
        "status": "Open"
    }

    save_record(filename, record)
    print("Item saved successfully. Your ID is:", new_id)


def search_records():
    print("\n--- Search Items ---")
    query = input("Enter keyword: ").strip().lower()

    if query == "":
        print("Keyword cannot be empty.")
        return

    lost_records = load_records(LOST_FILE)
    found_records = load_records(FOUND_FILE)

    found_any = False
    number = 1

    print("\n--- Search Results ---")

    for number, item in enumerate(lost_records, start=1):
        if (query in item["item"].lower() or
                query in item["category"].lower() or
                query in item["location"].lower()):
            print(number, "[LOST]", item["id"], item["item"],
                  item["category"], item["location"], item["date"])
            found_any = True

    start_number = len(lost_records) + 1
    for number, item in enumerate(found_records, start=start_number):
        if (query in item["item"].lower() or
                query in item["category"].lower() or
                query in item["location"].lower()):
            print(number, "[FOUND]", item["id"], item["item"],
                  item["category"], item["location"], item["date"])
            found_any = True

    if found_any == False:
        print("No matching items found.")


def match_items():
    print("\n--- Possible Matches ---")

    lost_records = load_records(LOST_FILE)
    found_records = load_records(FOUND_FILE)

    match_count = 0

    for lost in lost_records:
        if lost["status"] != "Open":
            continue

        for found in found_records:
            if found["status"] != "Open":
                continue

            score = 0

            lost_name = lost["item"].lower()
            found_name = found["item"].lower()

            if lost_name == found_name:
                score = score + 40
            elif lost_name in found_name or found_name in lost_name:
                score = score + 20

            if lost["category"].lower() == found["category"].lower():
                score = score + 20

            if lost["location"].lower() == found["location"].lower():
                score = score + 25

            if lost["date"] == found["date"]:
                score = score + 15

            if score >= 40:
                match_count = match_count + 1
                print("\nMatch Found! Score:", score, "/ 100")
                print("Lost item:", lost["item"], "| Location:", lost["location"])
                print("Reported by:", lost["name"], "| Contact:", lost["contact"])
                print("Found item:", found["item"], "| Location:", found["location"])
                print("Reported by:", found["name"], "| Contact:", found["contact"])
                print("Please contact each other to return the item.")

    if match_count == 0:
        print("No possible matches found.")


def show_statistics():
    lost_records = load_records(LOST_FILE)
    found_records = load_records(FOUND_FILE)

    open_lost = 0
    open_found = 0

    for item in lost_records:
        if item["status"] == "Open":
            open_lost = open_lost + 1

    for item in found_records:
        if item["status"] == "Open":
            open_found = open_found + 1

    print("\n--- Statistics ---")
    print("Total lost items :", len(lost_records))
    print("Open lost items  :", open_lost)
    print("Total found items:", len(found_records))
    print("Open found items :", open_found)


def main():
    setup_files()

    while True:
        print("\n==============================")
        print("CAMPUS LOST AND FOUND SYSTEM")
        print("==============================")
        print("1. Report Lost Item")
        print("2. Report Found Item")
        print("3. Search Items")
        print("4. Find Possible Matches")
        print("5. View Statistics")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            report_item("lost")
        elif choice == "2":
            report_item("found")
        elif choice == "3":
            search_records()
        elif choice == "4":
            match_items()
        elif choice == "5":
            show_statistics()
        elif choice == "6":
            print("Thank you for using the system.")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 6.")


main()
