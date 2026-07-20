from utils import *
from core import *
import json
import os


def show_menu():
    while True:
        print("\n" + "=" * 60)
        print("List of options:")
        print("""1. Mask data from file
2. Mask data from text
3. Unmask data
4. Manage keywords
5. Exit""")
        choice = input("Enter your choice: ")

        match choice:
            case "1":
                mask_from_file()
                return
            case "2":
                mask_from_text()
                return
            case "3":
                unmask_data_main()
                return
            case "4":
                manage_keywords()
                return
            case "5":
                print("Exiting...")
                return
            case _:
                print("Invalid, please enter 1-5.\n")


def mask_from_file():
    print("\n Reading...")

    if not os.path.exists("data/input.txt"):
        print("File data/input.txt not found!")
        print("Please create the file or use option 2 to enter text.")
        return
    content = read_file("data/input.txt")
    if not content:
        print("File not found")
        return
    print("Success!\n")

    masked_text, mapping = mask_data(content)
    write_file("output/anonymized.txt", masked_text)

    with open("output/mapping.json", "w", encoding='utf-8') as f:
        json.dump(mapping, f, ensure_ascii=False, indent=2)

    print(f"Masked {len(mapping)} values!")
    print(f"Saved: output/anonymized.txt")
    print(f"Saved: output/mapping.json")


def mask_from_text():
    print("\n📝 Enter your text (Click 'END' to finish ):")

    lines = []
    while True:
        line = input()
        if line == "END":
            break
        lines.append(line)

    if not lines:
        print("Data not found!")
        return

    text = "\n".join(lines)

    masked_text, mapping = mask_data(text)


    print("\n Masked text:")
    print("-" * 60)
    print(masked_text)
    print("-" * 60)

    save = input("\n💾 Do you want to save file? (y/n): ")
    if save.lower() == 'y':
        write_file("output/anonymized.txt", masked_text)
        with open("output/mapping.json", "w", encoding='utf-8') as f:
            json.dump(mapping, f, ensure_ascii=False, indent=2)
        print("Saved!")


def unmask_data_main():
    print("\nUnmasking...")

    if not os.path.exists("output/mapping.json"):
        print("Not found output/mapping.json")
        return

    if not os.path.exists("output/anonymized.txt"):
        print("Not found output/anonymized.txt")
        return

    with open("output/mapping.json", "r", encoding='utf-8') as f:
        mapping = json.load(f)

    masked_text = read_file("output/anonymized.txt")

    restored = unmask_data(masked_text, mapping)

    write_file("output/restored.txt", restored)
    print("Unmask successfully!")
    print(f"Saved: output/restored.txt")


def manage_keywords():
    while True:
        file_path = "data/keywords.txt"
        print("\nManage keywords")
        print("=" * 60)

        keywords = load_keywords()
        print("="*60)
        print("List of keywords:")
        if keywords:
            for i, kw in enumerate(keywords, 1):
                print(f"   {i}. {kw}")
        else:
            print("No keywords")

        print("=" * 60)
        print("Options:")
        print("    1. Add keywords")
        print("    2. Delete keywords")
        print("    3. Exit")


        choice = input("Enter your choice (1-3): ")

        if choice == "1":
            new_kw = input("Enter new keywords: ").strip()
            if new_kw:
                if add_keyword(file_path, keywords, new_kw):
                    print(f"Added: '{new_kw}'")
                else:
                    print(f"'{new_kw}' has existed")

        elif choice == "2":
            old_kw = input("Enter delete keywords: ").strip()
            if old_kw:
                if remove_keyword(file_path, keywords, old_kw):
                    print(f"Deleted: '{old_kw}'")
                else:
                    print(f"'{old_kw}' not found!")

        elif choice == "3":
            return

        else:
            print("Your choice is not valid! Please enter 1-3!")


if __name__ == "__main__":
    show_menu()