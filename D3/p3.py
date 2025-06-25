def hangman():
    import random

    words = ["python", "hangman", "challenge", "programming", "developer"]
    word = random.choice(words)
    guessed_letters = set()
    attempts = 6
    word_completion = "_" * len(word)

    print("Welcome to Hangman!")
    print("Guess the word:")
    print(" ".join(word_completion))
    print(f"You have {attempts} attempts left.")

    while attempts > 0 and "_" in word_completion:
        guess = input("Enter a letter: ").lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single letter.")
            continue

        if guess in guessed_letters:
            print("You already guessed that letter.")
            continue

        guessed_letters.add(guess)

        if guess in word:
            word_completion = "".join(
                [letter if letter in guessed_letters else "_" for letter in word]
            )
            print(f"Good guess! you have {attempts} attempts left.")
        else:
            attempts -= 1
            print(f"Wrong guess! You have {attempts} attempts left.")

        print(" ".join(word_completion))
    if "_" not in word_completion:
        print("Congratulations! You've guessed the word:", word)
    else:
        print("Sorry, you've run out of attempts. The word was:", word)


hangman()

# ---------------------------------------------------------------------------------------------------------------------------------------------------------- #


def sum_all(numbers):
    for i in range(len(numbers)):
        if not isinstance(numbers[i], (int, float)):
            raise ValueError(f"Invalid value at index {i}: {numbers[i]}")
    return sum(numbers)


def sum_all_unknown(*args):
    total = 0
    for arg in args:
        if isinstance(arg, (int, float)):
            total += arg
        elif isinstance(arg, list):
            total += sum_all(arg)
        else:
            raise ValueError(f"Invalid argument type: {type(arg)}")
    return total


# sum_all([1, 2, 3])  # Output: 6
# sum_all_unknown(1, 2, [3, 4], 5)  # Output: 15
# sum_all_unknown(1, 2, 3) # Output: 6

# ---------------------------------------------------------------------------------------------------------------------------------------------------------- #

lista_numeros = [1, 2, 15, 7, 2]


def remueve_repetido(lista):
    pas = set()
    uni = []
    for l in lista:
        if l not in pas:
            pas.add(l)
            uni.append(l)
    return uni


def reducir_lista(lista_numeros):
    nueva_lista = remueve_repetido(lista_numeros)
    nueva_lista.remove(max(lista_numeros))
    return nueva_lista


def promedio(lista_numeros):
    return sum(lista_numeros) / len(lista_numeros)


# ---------------------------------------------------------------------------------------------------------------------------------------------------------- #


def sum_abs(*args):
    total = 0
    for arg in args:
        if isinstance(arg, (int, float)):
            total += abs(arg)
        elif isinstance(arg, list):
            total += sum(abs(x) for x in arg if isinstance(x, (int, float)))
        else:
            raise ValueError(f"Invalid argument type: {type(arg)}")
    return total


def average(**kwargs):
    total = 0
    count = 0
    for key, value in kwargs.items():
        if isinstance(value, (int, float)):
            total += value
            count += 1
        elif isinstance(value, list):
            for item in value:
                if isinstance(item, (int, float)):
                    total += item
                    count += 1
        else:
            raise ValueError(f"Invalid argument type for {key}: {type(value)}")
    return total / count if count > 0 else 0


# average(a=1, b=2, c=[3, 4], d=5)  # Output: 3.0
# sum_abs(1, -2, [3, -4], 5)  # Output: 15

# ---------------------------------------------------------------------------------------------------------------------------------------------------------- #


def return_by_condition(a, b, c):
    list_of_numbers = [a, b, c]
    list_of_numbers.sort()
    sum_of_numbers = sum(list_of_numbers)
    if sum_of_numbers > 15:
        return max(list_of_numbers)
    elif sum_of_numbers < 10:
        return min(list_of_numbers)
    elif sum_of_numbers >= 10 and sum_of_numbers <= 15:
        return list_of_numbers[1]
    else:
        return "Invalid input"


# print(return_by_condition(5, 4, 2))
# print(return_by_condition(8, 4, 7))
# print(return_by_condition(1, 2, 3))


def do_smt(word):
    unique_letters = sorted(set(word))
    print(unique_letters)


# do_smt("entertainment")


def is_zero_twice_consecutive(*numbers):
    if len(numbers) < 2:
        return False
    for i in range(len(numbers) - 1):
        if numbers[i] == 0 and numbers[i + 1] == 0:
            return True
    return False


# print(is_zero_twice_consecutive(1, 0, 0, 3))  # Output: True
# print(is_zero_twice_consecutive(1, 2, 3))  # Output: False
# print(is_zero_twice_consecutive(6,0,5,1,0,3,0,1))


def count_primes(number):
    primes = []
    for num in range(2, number + 1):
        if num % 2 == 0 and num > 2:
            primes.append(num)
        else:
            continue
    return len(primes)


print(count_primes(10))  # Output: 4 (2, 3, 5, 7)

# ---------------------------------------------------------------------------------------------------------------------------------------------------------- #
