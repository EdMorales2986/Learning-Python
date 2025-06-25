def file_read():
    try:
        with open("test1.txt", "r") as file:
            content = file.read()
            print(content)
            file.close()
    except FileNotFoundError:
        print("File not found. Please check the file path.")
    except IOError:
        print("An error occurred while reading the file.")


def file_read_lines():
    try:
        with open("test1.txt", "r") as file:
            lines = file.readlines()
            for line in lines:
                print(line.strip())
            file.close()
    except FileNotFoundError:
        print("File not found. Please check the file path.")
    except IOError:
        print("An error occurred while reading the file.")


# ---------------------------------------------------------------------------------------------------------------------------------------------------------- #


def file_write():
    try:
        with open("test1.txt", "w") as file:
            file.write("Hello, this is a test file.")
            print("File written successfully.")
            file.close()
    except FileNotFoundError:
        print("File not found. Please check the file path.")
    except IOError:
        print("An error occurred while writing to the file.")


def file_write_lines():
    try:
        with open("test1.txt", "w") as file:
            lines = ["First line.\n", "Second line.\n", "Third line.\n"]
            file.writelines(lines)
            print("Lines written successfully.")
            file.close()
    except FileNotFoundError:
        print("File not found. Please check the file path.")
    except IOError:
        print("An error occurred while writing lines to the file.")


# ---------------------------------------------------------------------------------------------------------------------------------------------------------- #


def file_append():
    try:
        with open("test1.txt", "a") as file:
            file.write("\nAppending a new line to the file.")
            print("File appended successfully.")
            file.close()
    except FileNotFoundError:
        print("File not found. Please check the file path.")
    except IOError:
        print("An error occurred while appending to the file.")


def file_append_lines():
    try:
        with open("test1.txt", "a") as file:
            lines = ["Appending first line.\n", "Appending second line.\n"]
            file.writelines(lines)
            print("Lines appended successfully.")
            file.close()
    except FileNotFoundError:
        print("File not found. Please check the file path.")
    except IOError:
        print("An error occurred while appending lines to the file.")


# ---------------------------------------------------------------------------------------------------------------------------------------------------------- #

import pathlib
import os


def file_path_operations():
    print("File Path Operations:")
    print("1. Get absolute path")
    print("2. Check if file exists")
    print("3. Get file size")

    choice = input("Enter your choice (1-3): ")

    if choice == "1":
        path = pathlib.Path("test1.txt")
        print(f"Absolute path: {path.resolve()}")
    elif choice == "2":
        path = pathlib.Path("test1.txt")
        if path.exists():
            print("File exists.")
        else:
            print("File does not exist.")
    elif choice == "3":
        path = pathlib.Path("test1.txt")
        if path.exists():
            print(f"File size: {path.stat().st_size} bytes")
        else:
            print("File does not exist.")
    else:
        print("Invalid choice. Please try again.")


def os_path_operations():
    print("OS Path Operations:")
    print("1. Get absolute path")
    print("2. Check if file exists")
    print("3. Get file size")

    choice = input("Enter your choice (1-3): ")

    if choice == "1":
        path = os.path.abspath("test1.txt")
        print(f"Absolute path: {path}")
    elif choice == "2":
        if os.path.exists("test1.txt"):
            print("File exists.")
        else:
            print("File does not exist.")
    elif choice == "3":
        if os.path.exists("test1.txt"):
            print(f"File size: {os.path.getsize('test1.txt')} bytes")
        else:
            print("File does not exist.")
    else:
        print("Invalid choice. Please try again.")


def remove_file():
    try:
        os.remove("test1.txt")
        print("File removed successfully.")
    except FileNotFoundError:
        print("File not found. Please check the file path.")
    except IOError:
        print("An error occurred while removing the file.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


def rename_file():
    try:
        os.rename("test1.txt", "renamed_test1.txt")
        print("File renamed successfully.")
    except FileNotFoundError:
        print("File not found. Please check the file path.")
    except IOError:
        print("An error occurred while renaming the file.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


def create_directory():
    try:
        os.mkdir("new_directory")
        print("Directory created successfully.")
    except FileExistsError:
        print("Directory already exists.")
    except IOError:
        print("An error occurred while creating the directory.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


def remove_directory():
    try:
        os.rmdir("new_directory")
        print("Directory removed successfully.")
    except FileNotFoundError:
        print("Directory not found. Please check the directory path.")
    except OSError:
        print("Directory is not empty or cannot be removed.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


def list_directory_contents():
    try:
        contents = os.listdir(".")
        print("Directory contents:")
        for item in contents:
            print(item)
    except OSError:
        print("An error occurred while listing the directory contents.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


def list_all_txt_files():
    try:
        contents = os.listdir(".")
        txt_files = [file for file in contents if file.endswith(".txt")]
        print("Text files in the directory:")
        for file in txt_files:
            print(file)
    except OSError:
        print("An error occurred while listing the text files.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


def deep_list_directory_contents():
    try:
        for root, dirs, files in os.walk("."):
            print(f"Directory: {root}")
            for dir in dirs:
                print(f"  Subdirectory: {dir}")
            for file in files:
                print(f"  File: {file}")
    except OSError:
        print("An error occurred while deep listing the directory contents.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


# ---------------------------------------------------------------------------------------------------------------------------------------------------------- #


def file_operations():
    print("File Operations:")
    print("1. Read file")
    print("2. Read file lines")
    print("3. Write to file")
    print("4. Write lines to file")
    print("5. Append to file")
    print("6. Append lines to file")

    choice = input("Enter your choice (1-6): ")

    if choice == "1":
        file_read()
    elif choice == "2":
        file_read_lines()
    elif choice == "3":
        file_write()
    elif choice == "4":
        file_write_lines()
    elif choice == "5":
        file_append()
    elif choice == "6":
        file_append_lines()
    else:
        print("Invalid choice. Please try again.")


# ---------------------------------------------------------------------------------------------------------------------------------------------------------- #


def add_recipe():
    os.system("cls")
    recipe_name = input("Enter the name of the new recipe: ")
    category_name = input("Enter the category for the new recipe: ")
    recipe_content = input("Enter the content of the recipe: ")
    try:
        category_path = pathlib.Path(f"recipes/{category_name}")
        if not category_path.exists():
            print(f"Category '{category_name}' does not exist. Creating it now.")
            category_path.mkdir(parents=True, exist_ok=True)
        recipe_path = category_path / f"{recipe_name}.txt"
        with open(recipe_path, "w") as recipe_file:
            recipe_file.write(recipe_content)
        print(
            f"Recipe '{recipe_name}' added successfully in category '{category_name}'."
        )
    except IOError as e:
        print(f"An error occurred while adding the recipe: {e}")


def add_category():
    os.system("cls")
    category_name = input("Enter the name of the new category: ")
    try:
        category_path = pathlib.Path(f"recipes/{category_name}")
        if not category_path.exists():
            category_path.mkdir(parents=True, exist_ok=True)
            print(f"Category '{category_name}' created successfully.")
        else:
            print(f"Category '{category_name}' already exists.")
    except IOError as e:
        print(f"An error occurred while creating the category: {e}")


def remove_recipe():
    os.system("cls")
    recipe_name = input("Enter the name of the recipe to remove: ")
    category_name = input("Enter the category of the recipe: ")
    try:
        recipe_path = pathlib.Path(f"recipes/{category_name}/{recipe_name}.txt")
        if recipe_path.exists():
            recipe_path.unlink()
            print(
                f"Recipe '{recipe_name}' removed successfully from category '{category_name}'."
            )
        else:
            print(
                f"Recipe '{recipe_name}' does not exist in category '{category_name}'."
            )
    except IOError as e:
        print(f"An error occurred while removing the recipe: {e}")


def remove_category():
    os.system("cls")
    category_name = input("Enter the name of the category to remove: ")
    try:
        category_path = pathlib.Path(f"recipes/{category_name}")
        if category_path.exists():
            for item in category_path.iterdir():
                item.unlink()  # Remove files in the category
            category_path.rmdir()  # Remove the empty directory
            print(f"Category '{category_name}' removed successfully.")
        else:
            print(f"Category '{category_name}' does not exist.")
    except IOError as e:
        print(f"An error occurred while removing the category: {e}")


def show_recipes():
    os.system("cls")
    try:
        for root, dirs, files in os.walk("recipes"):
            if root == "recipes":
                continue
            print(f"Category: {os.path.basename(root)}")
            for file in files:
                if file.endswith(".txt"):
                    print(f"  Recipe: {file}")
    except OSError as e:
        print(f"An error occurred while listing recipes: {e}")


def show_categories():
    os.system("cls")
    try:
        categories = [d for d in pathlib.Path("recipes").iterdir() if d.is_dir()]
        print("Categories:")
        for category in categories:
            print(f"- {category.name}")
    except OSError as e:
        print(f"An error occurred while listing categories: {e}")


def read_recipe():
    os.system("cls")
    recipe_name = input("Enter the name of the recipe to read: ")
    category_name = input("Enter the category of the recipe: ")
    try:
        recipe_path = pathlib.Path(f"recipes/{category_name}/{recipe_name}.txt")
        if recipe_path.exists():
            with open(recipe_path, "r") as recipe_file:
                content = recipe_file.read()
                print(
                    f"Recipe '{recipe_name}' in category '{category_name}': {content}"
                )
        else:
            print(
                f"Recipe '{recipe_name}' does not exist in category '{category_name}'."
            )
    except IOError as e:
        print(f"An error occurred while reading the recipe: {e}")


def recipe_administrator():
    print("Welcome to the Recipe Administrator!")
    print(f"Recipes are located: {pathlib.Path('recipes').absolute()}")
    total_recipes = 0
    try:
        for root, dirs, files in os.walk("recipes"):
            for file in files:
                if file.endswith(".txt"):
                    total_recipes += 1
                    # print(f"Recipe found: {os.path.join(root, file)}")
        print(f"Total recipes found: {total_recipes}")
    except OSError as e:
        print(f"An error occurred while accessing the recipes: {e}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
    choice = input(
        "What would you like to do?\n1. Add a new recipe\n2. Add a new category\n3. Remove a recipe\n4. Remove a category\n5. List all recipes\n6. List all categories\n7. Read recipe\n8. Exit\nEnter your choice (1-7): "
    )
    if choice == "1":
        add_recipe()
    elif choice == "2":
        add_category()
    elif choice == "3":
        remove_recipe()
    elif choice == "4":
        remove_category()
    elif choice == "5":
        show_recipes
    elif choice == "6":
        show_categories()
    elif choice == "7":
        read_recipe()
    elif choice == "8":
        print("Exiting the Recipe Administrator. Goodbye!")
        return
    else:
        print("Invalid choice. Please try again.")


recipe_administrator()


def walk_vs_glob():
    print("Comparing os.walk and pathlib.Path.glob:")
    print("1. os.walk")
    print("2. pathlib.Path.glob")

    choice = input("Enter your choice (1-2): ")

    if choice == "1":
        for root, dirs, files in os.walk("."):
            for file in files:
                if file.endswith(".txt"):
                    print(f"Found text file: {os.path.join(root, file)}")
    elif choice == "2":
        for txt_file in pathlib.Path(".").glob("**/*.txt"):
            print(f"Found text file: {txt_file}")
    else:
        print("Invalid choice. Please try again.")
