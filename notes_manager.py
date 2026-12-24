# # import json

# # def load_notes():
# #     try:
# #         with open("notes.json", "r") as file:
# #             notes = json.load(file)
# #         return notes

# #     except FileNotFoundError:
# #         return []


# #     notes = load_notes()

# # print(notes)




# import json

# def load_notes():
#     try:
#         with open("notes.json", "r") as file:
#             notes = json.load(file)
#         return notes

#     except FileNotFoundError:
#         return []


# # Calling the function
# notes = load_notes()

# print(notes)


# def add_note(note):
#     notes = load_notes()

#     notes.append(note)

#     with open("notes.json", "w") as file:
#         json.dump(notes, file, indent=4)

#     print("Note added successfully!")

# # add_note("I am learning Python.")
# # add_note("I want to become a GenAI Developer.")


# def view_notes():
#     notes = load_notes()

#     if not notes:
#         print("No notes found!")
#     else:
#         print("\nYour Saved Notes:")

#         for index, note in enumerate(notes, start=1):
#             print(f"{index}. {note}")


# def delete_note():
#     notes = load_notes()

#     if not notes:
#         print("No notes available to delete!")
#         return

#     view_notes()

#     note_number = int(input("\nEnter note number to delete: "))

#     if 1 <= note_number <= len(notes):
#         deleted_note = notes.pop(note_number - 1)

#         with open("notes.json", "w") as file:
#             json.dump(notes, file, indent=4)

#         print(f"Deleted: {deleted_note}")

#     else:
#         print("Invalid note number!")




import json
import os

# 1. Load notes from JSON file
def load_notes():
    try:
        with open("notes.json", "r") as file:
            return json.load(file)

    except FileNotFoundError:
        return []

    except json.JSONDecodeError:
        return []


# 2. Save notes to JSON file
def save_notes(notes):
    with open("notes.json", "w") as file:
        json.dump(notes, file, indent=4)


# 3. Add a new note
def add_note():
    note = input("Enter your note: ").strip()

    if not note:
        print("Note cannot be empty!")
        return

    notes = load_notes()
    notes.append(note)

    save_notes(notes)

    print("Note added successfully!")


# 4. View all notes
def view_notes():
    notes = load_notes()

    if not notes:
        print("\nNo notes found!")
        return

    print("\n========== YOUR NOTES ==========")

    for index, note in enumerate(notes, start=1):
        print(f"{index}. {note}")


# 5. Delete a note
def delete_note():
    notes = load_notes()

    if not notes:
        print("\nNo notes available to delete!")
        return

    view_notes()

    try:
        note_number = int(input("\nEnter note number to delete: "))

        if 1 <= note_number <= len(notes):
            deleted_note = notes.pop(note_number - 1)

            save_notes(notes)

            print(f"Deleted successfully: {deleted_note}")

        else:
            print("Invalid note number!")

    except ValueError:
        print("Please enter a valid number!")


# 6. Main menu
def main():

    while True:
        print("\n========== PERSONAL NOTES MANAGER ==========")
        print("1. Add Note")
        print("2. View Notes")
        print("3. Delete Note")
        print("4. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            add_note()

        elif choice == "2":
            view_notes()

        elif choice == "3":
            delete_note()

        elif choice == "4":
            print("Thank you for using Notes Manager!")
            break

        else:
            print("Invalid choice! Please try again.")


# Program execution starts here
if __name__ == "__main__":
    main()
