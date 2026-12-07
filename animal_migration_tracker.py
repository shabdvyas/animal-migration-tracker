#!/usr/bin/env python3
"""Animal Migration Tracker - follow great animal migrations through the year.

Look up migrations by month to see which animals are on the move, or search
a species to see its full migration calendar and route.
"""

MIGRATIONS = [
    {"species": "Arctic Tern", "months": [4, 5, 8, 9],
     "route": "Arctic to Antarctica and back - 70,000 km a year",
     "fact": "The longest migration of any animal: it sees two summers a year."},
    {"species": "Monarch Butterfly", "months": [3, 4, 9, 10],
     "route": "North America to Mexico (up to 4,000 km)",
     "fact": "No single butterfly completes the whole journey - it takes 4 generations."},
    {"species": "Wildebeest", "months": [1, 2, 6, 7, 10],
     "route": "Serengeti to Masai Mara, Kenya and Tanzania",
     "fact": "Over 1.5 million wildebeest move in one huge herd."},
    {"species": "Humpback Whale", "months": [4, 5, 10, 11],
     "route": "Polar feeding grounds to tropical breeding waters",
     "fact": "Humpbacks travel up to 8,000 km without eating."},
    {"species": "Bar-tailed Godwit", "months": [3, 9],
     "route": "Alaska to New Zealand - 11,000 km non-stop",
     "fact": "Flies for 8 days straight without landing, eating or drinking."},
    {"species": "Caribou", "months": [4, 5, 9, 10],
     "route": "Arctic tundra, Alaska and Canada",
     "fact": "Caribou migrate further over land than any other land animal."},
    {"species": "Siberian Crane", "months": [3, 4, 10, 11],
     "route": "Siberia to India and China",
     "fact": "One of the rarest cranes - it flies thousands of kilometres to winter in India."},
    {"species": "Leatherback Turtle", "months": [5, 6, 11, 12],
     "route": "Across the Pacific and Atlantic oceans",
     "fact": "The largest turtle on Earth, weighing up to 900 kg."},
    {"species": "African Elephant", "months": [6, 7, 12, 1],
     "route": "Savannas of East and Southern Africa",
     "fact": "Elephants follow ancient routes remembered by the oldest females."},
    {"species": "Salmon", "months": [7, 8, 9],
     "route": "Ocean back up the rivers where they were born",
     "fact": "Salmon smell their home river and swim upstream to spawn."},
]

MONTH_NAMES = ["January", "February", "March", "April", "May", "June",
               "July", "August", "September", "October", "November", "December"]


def by_month(month):
    return [m for m in MIGRATIONS if month in m["months"]]


def by_species(term):
    return [m for m in MIGRATIONS if term.lower() in m["species"].lower()]


def print_migration(m):
    months = ", ".join(MONTH_NAMES[m - 1] for m in m["months"])
    print(f"\n{m['species']}")
    print(f"  Active months: {months}")
    print(f"  Route: {m['route']}")
    print(f"  {m['fact']}")


def month_flow():
    try:
        month = int(input("Enter a month number (1-12): ").strip())
    except ValueError:
        print("Please enter a number from 1 to 12.")
        return
    if not 1 <= month <= 12:
        print("Month must be between 1 and 12.")
        return
    matches = by_month(month)
    print(f"\n--- Migrations in {MONTH_NAMES[month - 1]} ---")
    if not matches:
        print("No major migrations recorded for this month.")
        return
    for m in matches:
        print_migration(m)


def species_flow():
    term = input("Enter a species name (or part of it): ").strip()
    matches = by_species(term)
    if not matches:
        print("No species found - try e.g. 'whale' or 'crane'.")
        return
    for m in matches:
        print_migration(m)


def list_all():
    print("\n--- All Tracked Migrations ---")
    for m in MIGRATIONS:
        print_migration(m)


def main():
    print("=== Animal Migration Tracker ===")
    print("Follow the great journeys of migrating animals.")
    while True:
        print("\n1. Migrations by month")
        print("2. Search a species")
        print("3. List all migrations")
        print("0. Exit")
        choice = input("Choose an option: ").strip()
        if choice == "1":
            month_flow()
        elif choice == "2":
            species_flow()
        elif choice == "3":
            list_all()
        elif choice == "0":
            print("Safe travels!")
            break
        else:
            print("Invalid choice - try 1, 2, 3 or 0.")


if __name__ == "__main__":
    main()
