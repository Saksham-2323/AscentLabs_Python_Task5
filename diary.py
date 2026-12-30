"""Digital Diary: write dated journal entries to a file, read them back and search them."""

from datetime import date, datetime

DIARY_FILE = "diary.txt"
SEPARATOR = " | "
DATE_FORMAT = "%Y-%m-%d"

MENU = """
=== Digital Diary ===
1. Write today's entry
2. Read all entries
3. Search entries by keyword
4. View entries for a date
5. List dates with entries
6. Edit an entry
7. Delete an entry
8. Quit
"""


# ---------- File handling (each entry is one line: "YYYY-MM-DD | text") ----------

def read_entries():
    """Return all saved entries as (date, text) pairs, or [] if there is no diary yet."""
    try:
        with open(DIARY_FILE, "r", encoding="utf-8") as file:
            lines = file.read().splitlines()
    except FileNotFoundError:
        return []

    entries = []
    for line in lines:
        entry_date, found, text = line.partition(SEPARATOR)
        if found and text.strip():
            entries.append((entry_date, text))
    return entries


def append_entry(entry_date, text):
    """Add one entry to the end of the diary file (creating the file if needed)."""
    with open(DIARY_FILE, "a", encoding="utf-8") as file:
        file.write(f"{entry_date}{SEPARATOR}{text}\n")


def write_entries(entries):
    """Replace the whole diary file with these entries (used after an edit or delete)."""
    with open(DIARY_FILE, "w", encoding="utf-8") as file:
        for entry_date, text in entries:
            file.write(f"{entry_date}{SEPARATOR}{text}\n")


# ---------- Search and date logic (they return values, never print) ----------

def parse_date(text):
    """Return a date as YYYY-MM-DD, or None if the text isn't a valid date."""
    try:
        return datetime.strptime(text.strip(), DATE_FORMAT).date().isoformat()
    except ValueError:
        return None


def search_entries(entries, keyword):
    """Return the positions of entries containing the keyword (ignoring case)."""
    keyword = keyword.strip().lower()
    return [i for i, (_, text) in enumerate(entries) if keyword in text.lower()]


def entries_on_date(entries, entry_date):
    """Return the positions of entries written on a given date."""
    return [i for i, (saved_date, _) in enumerate(entries) if saved_date == entry_date]


def count_entries_by_date(entries):
    """Return {date: number of entries}, with the dates in order."""
    counts = {}
    for entry_date, _ in entries:
        counts[entry_date] = counts.get(entry_date, 0) + 1
    return dict(sorted(counts.items()))


# ---------- Menu actions (the only place that talks to the user) ----------

def count_label(count):
    """Return '1 entry' or '3 entries'."""
    return f"{count} entry" if count == 1 else f"{count} entries"


def show_entries(entries, positions):
    for position in positions:
        entry_date, text = entries[position]
        print(f"  {position + 1}. [{entry_date}] {text}")


def ask_entry_position(entries):
    """Show every entry, ask for a number, and return its position (or None)."""
    show_entries(entries, range(len(entries)))
    choice = input("Entry number: ").strip()
    if choice.isdigit() and 1 <= int(choice) <= len(entries):
        return int(choice) - 1
    print(f"Please enter a number from 1 to {len(entries)}.")
    return None


def handle_write():
    text = input("Dear diary... ").strip()
    if not text:
        print("An empty entry wasn't saved.")
        return
    append_entry(date.today().isoformat(), text)
    print("Entry saved.")


def handle_read_all():
    entries = read_entries()
    if not entries:
        print("Your diary is empty. Write your first entry with option 1.")
        return
    print(f"\nYour diary ({count_label(len(entries))}):")
    show_entries(entries, range(len(entries)))


def handle_search():
    keyword = input("Keyword to search for: ").strip()
    if not keyword:
        print("Please type a keyword.")
        return
    entries = read_entries()
    matches = search_entries(entries, keyword)
    if not matches:
        print(f'No entries mention "{keyword}".')
        return
    print(f'\nFound {count_label(len(matches))} mentioning "{keyword}":')
    show_entries(entries, matches)


def handle_view_date():
    entry_date = parse_date(input("Date to view (YYYY-MM-DD): "))
    if entry_date is None:
        print("That isn't a valid date. Use the format YYYY-MM-DD, for example 2026-12-22.")
        return
    entries = read_entries()
    matches = entries_on_date(entries, entry_date)
    if not matches:
        print(f"No entries on {entry_date}.")
        return
    print(f"\nEntries on {entry_date}:")
    show_entries(entries, matches)


def handle_list_dates():
    counts = count_entries_by_date(read_entries())
    if not counts:
        print("Your diary is empty. Write your first entry with option 1.")
        return
    print("\nDates with entries:")
    for entry_date, count in counts.items():
        print(f"  {entry_date}  ({count_label(count)})")


def handle_edit():
    entries = read_entries()
    if not entries:
        print("Your diary is empty, so there is nothing to edit.")
        return
    position = ask_entry_position(entries)
    if position is None:
        return
    new_text = input("New text: ").strip()
    if not new_text:
        print("The entry can't be empty. Nothing was changed.")
        return
    entries[position] = (entries[position][0], new_text)
    write_entries(entries)
    print("Entry updated.")


def handle_delete():
    entries = read_entries()
    if not entries:
        print("Your diary is empty, so there is nothing to delete.")
        return
    position = ask_entry_position(entries)
    if position is None:
        return
    if input("Delete this entry? (y/n): ").strip().lower() != "y":
        print("Cancelled, nothing was deleted.")
        return
    del entries[position]
    write_entries(entries)
    print("Entry deleted.")


def main():
    actions = {
        "1": handle_write,
        "2": handle_read_all,
        "3": handle_search,
        "4": handle_view_date,
        "5": handle_list_dates,
        "6": handle_edit,
        "7": handle_delete,
    }
    while True:
        print(MENU)
        choice = input("Choose an option (1-8): ").strip()
        if choice == "8":
            print("Goodbye! Your diary is saved.")
            break
        action = actions.get(choice)
        if action is None:
            print("Please enter a number from 1 to 8.")
        else:
            action()


if __name__ == "__main__":
    main()
