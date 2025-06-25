PI = 3.1416
ABC = [
    "A",
    "B",
    "C",
    "D",
    "E",
    "F",
    "G",
    "H",
    "I",
    "J",
    "K",
    "L",
    "M",
    "N",
    "O",
    "P",
    "Q",
    "R",
    "S",
    "T",
    "U",
    "V",
    "W",
    "X",
    "Y",
    "Z",
]


def sum_numbers(a, b):
    return a + b


class Airplane:
    def __init__(self, model, capacity):
        self.model = model
        self.capacity = capacity

    def display_info(self):
        print(f"Modelo: {self.model}, Capacidad: {self.capacity} pasajeros")
