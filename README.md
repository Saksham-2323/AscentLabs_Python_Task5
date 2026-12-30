# AscentLabs_Python_Task5: Digital Diary

A command-line diary. Write a dated entry, close the program, and your thoughts are still there next time, because every entry is saved to a text file (`diary.txt`).

## Features

- Write today's entry, saved with its date (empty entries are rejected)
- Read back all past entries, in order
- Search entries by keyword (case-insensitive)
- A missing diary file on the first run is handled, so nothing crashes
- **Level-ups:**
  - View all entries for a particular date
  - List the dates that have entries, with a count for each
  - Edit an entry
  - Delete an entry (it asks you to confirm first)

## How to run

You need Python 3.8 or newer. No extra packages are required.

```bash
git clone https://github.com/Saksham-2323/AscentLabs_Python_Task5.git
cd AscentLabs_Python_Task5
python diary.py
```

On some systems the command is `python3 diary.py`.

The diary is saved as `diary.txt` in the folder you run the program from. Each line looks like `2026-12-22 | your entry`.

## Sample output

```
=== Digital Diary ===
1. Write today's entry
2. Read all entries
3. Search entries by keyword
4. View entries for a date
5. List dates with entries
6. Edit an entry
7. Delete an entry
8. Quit

Choose an option (1-8): 1
Dear diary... Today was a wonderful day. I attended college,
completed my practical work and learned Python.Entry saved.

=== Digital Diary ===
1. Write today's entry
2. Read all entries
3. Search entries by keyword
4. View entries for a date
5. List dates with entries
6. Edit an entry
7. Delete an entry
8. Quit

Choose an option (1-8): 2
Please enter a number from 1 to 8.

=== Digital Diary ===
1. Write today's entry
2. Read all entries
3. Search entries by keyword
4. View entries for a date
5. List dates with entries
6. Edit an entry
7. Delete an entry
8. Quit

Choose an option (1-8): 2

Your diary (1 entry):
  1. [2026-12-30] Today was a wonderful day. I attended college,

=== Digital Diary ===
1. Write today's entry
2. Read all entries
3. Search entries by keyword
4. View entries for a date
5. List dates with entries
6. Edit an entry
7. Delete an entry
8. Quit

Choose an option (1-8): 3
Keyword to search for: college

Found 1 entry mentioning "college":
  1. [2026-12-30] Today was a wonderful day. I attended college,

=== Digital Diary ===
1. Write today's entry
2. Read all entries
3. Search entries by keyword
4. View entries for a date
5. List dates with entries
6. Edit an entry
7. Delete an entry
8. Quit

Choose an option (1-8): 4
Date to view (YYYY-MM-DD): 2026-12-30

Entries on 2026-12-30:
  1. [2026-12-30] Today was a wonderful day. I attended college,

=== Digital Diary ===
1. Write today's entry
2. Read all entries
3. Search entries by keyword
4. View entries for a date
5. List dates with entries
6. Edit an entry
7. Delete an entry
8. Quit

Choose an option (1-8): 5

Dates with entries:
  2026-12-30  (1 entry)

=== Digital Diary ===
1. Write today's entry
2. Read all entries
3. Search entries by keyword
4. View entries for a date
5. List dates with entries
6. Edit an entry
7. Delete an entry
8. Quit

Choose an option (1-8): 6
  1. [2026-12-30] Today was a wonderful day. I attended college,
Entry number: 1
New text: Today was a wonderful day. I attended college,
completed my practical work and learned Python.Entry updated.

=== Digital Diary ===
1. Write today's entry
2. Read all entries
3. Search entries by keyword
4. View entries for a date
5. List dates with entries
6. Edit an entry
7. Delete an entry
8. Quit

Choose an option (1-8): 7
Please enter a number from 1 to 8.

=== Digital Diary ===
1. Write today's entry
2. Read all entries
3. Search entries by keyword
4. View entries for a date
5. List dates with entries
6. Edit an entry
7. Delete an entry
8. Quit

Choose an option (1-8): 7
  1. [2026-12-30] Today was a wonderful day. I attended college,
Entry number: 1
Delete this entry? (y/n): y
Entry deleted.

=== Digital Diary ===
1. Write today's entry
2. Read all entries
3. Search entries by keyword
4. View entries for a date
5. List dates with entries
6. Edit an entry
7. Delete an entry
8. Quit

Choose an option (1-8): 8
Goodbye! Your diary is saved.
```


## How the code is organised

- `read_entries`, `append_entry` and `write_entries` do all the file handling, using `with open(...)`.
- The search and date functions only return values and never print.
- The menu functions are the only ones that talk to the user.

## What I learned

Reading and writing text files, working with dates, searching text, and keeping file handling separate from the rest of the program.
