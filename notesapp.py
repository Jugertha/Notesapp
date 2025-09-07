# Simple Notes App (Command Line) with Add, View, Edit, Delete

def load_notes(filename="notes.txt"):
    try:
        with open(filename, "r") as f:
            return [line.strip() for line in f.readlines()]
    except FileNotFoundError:
        return []

def save_notes(notes, filename="notes.txt"):
    with open(filename, "w") as f:
        for note in notes:
            f.write(note + "\n")

def add_note(notes):
    note = input("Enter your note: ")
    notes.append(note)
    save_notes(notes)
    print("Note added.")

def view_notes(notes):
    if not notes:
        print("No notes yet.")
    else:
        print("Your notes:")
        for idx, note in enumerate(notes, 1):
            print(f"{idx}. {note}")

def delete_note(notes):
    view_notes(notes)
    if notes:
        try:
            idx = int(input("Enter the number of the note to delete: "))
            if 1 <= idx <= len(notes):
                removed = notes.pop(idx - 1)
                save_notes(notes)
                print(f"Deleted note: {removed}")
            else:
                print("Invalid number.")
        except ValueError:
            print("Please enter a valid number.")

def edit_note(notes):
    view_notes(notes)
    if notes:
        try:
            idx = int(input("Enter the number of the note to edit: "))
            if 1 <= idx <= len(notes):
                new_note = input("Enter the new content: ")
                notes[idx - 1] = new_note
                save_notes(notes)
                print("Note updated.")
            else:
                print("Invalid number.")
        except ValueError:
            print("Please enter a valid number.")

def main():
    notes = load_notes()
    while True:
        print("\nOptions: [1] Add Note [2] View Notes [3] Edit Note [4] Delete Note [5] Exit")
        choice = input("Choose an option: ")
        if choice == "1":
            add_note(notes)
        elif choice == "2":
            view_notes(notes)
        elif choice == "3":
            edit_note(notes)
        elif choice == "4":
            delete_note(notes)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid option.")

if __name__ == "__main__":
    main()