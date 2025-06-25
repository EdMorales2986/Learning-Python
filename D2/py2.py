# list --> l = [1,2,3,4,5]
# tuple --> t = (1,2,3,4,5)
# set --> s = {1,2,3,4,5}
# dict --> d = {'a': 1, 'b': 2, 'c': 3}


def working_with_list():
    l = [1, 2, 3, 4, 5]
    word = "hello world"
    print("List:", l)
    print("words:", word.split())
    print("phrase", " ".join(word.split()))
    print("First element:", l[0])
    print("Last element:", l[-1])
    l.append(6)
    print("After appending 6:", l)
    l.remove(3)
    print("After removing 3:", l)
    l.sort(reverse=True)
    print("After sorting:", l)
    l.pop()
    print("After popping last element:", l)
    new_list = list(range(10))  # Creating a new list with numbers from 0 to 9
    print("New list with range(10):", new_list)


def working_with_tuple():
    t = (1, 2, 3, 4, 5)
    print("Tuple:", t)
    print("First element:", t[0])
    print("Last element:", t[-1])
    # Tuples are immutable, so we cannot modify them
    print("Tuples cannot be modified directly.")
    t = t + (6,)  # Creating a new tuple
    print("After adding 6:", t)
    t = t[:-1]  # Removing last element by slicing
    print("After removing last element:", t)
    t = t[::-1]  # Reversing the tuple
    print("After reversing:", t)


def working_with_set():
    s = {1, 2, 3, 4, 5}  # s = set([1, 2, 3, 4, 5])
    ss = {7, 8, 9}
    print("Set:", s)
    print("Adding 6 to set")
    s.add(6)
    print("After adding 6:", s)
    s.remove(3)
    print("After removing 3:", s)
    print("Checking if 4 is in set:", 4 in s)
    print("Set after clearing:", s.clear())
    s.update([7, 8, 9])
    print("After updating with [7, 8, 9]:", s)
    s.discard(10)  # Discarding an element that doesn't exist
    print("After discarding 10 (not in set):", s)
    s.union(ss)  # Union with another set
    print("Union with {7, 8, 9}:", s.union(ss))
    s.pop()  # Popping an arbitrary element
    print("After popping an element:", s)


def working_with_dict():
    d = {"a": 1, "b": 2, "c": 3}
    print("Dictionary:", d)
    print("Value for key 'a':", d["a"])
    d["d"] = 4  # Adding a new key-value pair
    print("After adding key 'd':", d)
    del d["b"]  # Removing a key-value pair
    print("After removing key 'b':", d)
    print("Keys in dictionary:", list(d.keys()))
    print("Values in dictionary:", list(d.values()))
    print("Items in dictionary:", list(d.items()))
    d.pop("c")  # Popping a key-value pair
    print("After popping key 'c':", d)


# lists are mutable, tuples are immutable, sets are unordered collections of unique elements, and dictionaries are key-value pairs.
# working_with_list()
# working_with_tuple()
# working_with_set()
# working_with_dict()


def text_analyser():
    text = input("Enter text to analyze: ")
    first_letter = input("Enter the first letter to search for: ")
    second_letter = input("Enter the second letter to search for: ")
    third_letter = input("Enter the third letter to search for: ")

    count_first = text.lower().count(first_letter)
    count_second = text.lower().count(second_letter)
    count_third = text.lower().count(third_letter)

    count_words = len(text.split())
    first_word = text.split()[0] if count_words > 0 else ""
    last_word = text.split()[-1] if count_words > 0 else ""
    reversed_text = text[::-1]
    is_python_present = "python" in text.lower() or "PYTHON" in text.upper()

    print(f"Occurrences of '{first_letter}': {count_first}")
    print(f"Occurrences of '{second_letter}': {count_second}")
    print(f"Occurrences of '{third_letter}': {count_third}")
    print(f"Total words: {count_words}")
    print(f"First word: {first_word}")
    print(f"Last word: {last_word}")
    print(f"Reversed text: {reversed_text}")
    print(f"Is 'python' present in the text? {'Yes' if is_python_present else 'No'}")


# text_analyser()


def working_with_forloops():
    for i in range(
        1, 11
    ):  # Loop from 1 to 10 --> alternatively, you can use range(10) to loop from 0 to 9, even add step value like range(1, 11, 2) to loop through odd numbers
        print(f"Square of {i} is {i**2}")

    fruits = ["apple", "banana", "cherry"]
    for fruit in fruits:
        print(f"I like {fruit}")

    for index, fruit in enumerate(fruits):
        print(f"Fruit at index {index} is {fruit}")

    for i in range(1, 21):
        if i % 2 == 0:
            print(f"{i} is even")
        else:
            print(f"{i} is odd")

    lw = [char for char in "python"]
    print("Characters in 'python':", lw)


def working_with_whileloops():
    count = 0
    while count < 5:
        print(f"Count is {count}")
        count += 1

    number = 10
    while number > 0:
        print(f"Countdown: {number}")
        number -= 1

    user_input = ""
    while user_input.lower() != "exit":
        user_input = input("Type 'exit' to stop: ")
        print(f"You typed: {user_input}")


def working_with_zip():
    list1 = [1, 2, 3]
    list2 = ["a", "b", "c"]
    zipped = zip(list1, list2)
    print("Zipped:", list(zipped))

    # Unzipping
    zipped = zip(list1, list2)
    unzipped = zip(*zipped)
    print("Unzipped:", list(unzipped))


# working_with_forloops()
# working_with_whileloops()
# working_with_zip()


def guess_the_number():
    import random

    # random() for a float number between 0 and 1
    # use choice() to select a random element from a list
    # use shuffle() to shuffle a list in place
    number_to_guess = random.randint(1, 100)  # use uniform(1, 100) for float numbers
    attempts = 0
    guessed = False

    print("Welcome to 'Guess the Number'!")
    print("I have selected a number between 1 and 100. Try to guess it!")

    while not guessed:
        try:
            user_guess = int(input("Enter your guess: "))
            attempts += 1

            if user_guess < number_to_guess:
                print("Too low! Try again.")
            elif user_guess > number_to_guess:
                print("Too high! Try again.")
            else:
                guessed = True
                print(
                    f"Congratulations! You've guessed the number {number_to_guess} in {attempts} attempts."
                )
        except ValueError:
            print("Please enter a valid integer.")


guess_the_number()
