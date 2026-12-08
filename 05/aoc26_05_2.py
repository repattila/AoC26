import sys
from abc import ABC, abstractmethod
import re

class Button(ABC):
    @abstractmethod
    def change_value(self, input: int) -> int:
        pass

class Backspace(Button):
    def change_value(self, input: int) -> int:
        if input > 9:
            return int(str(input)[:-1])
        else:
            return 0

class ToOctal(Button):
    def change_value(self, input: int) -> int:
        return int(oct(input)[2:])

class Append(Button):
    digit: str

    def __init__(self, d: str) -> None:
        super().__init__()

        self.digit = d

    def change_value(self, input: int) -> int:
        return int(str(input) + self.digit)

class Multiply(Button):
    multiplier: int

    def __init__(self, m: str) -> None:
        super().__init__()

        self.multiplier = int(m)

    def change_value(self, input: int) -> int:
        return input * self.multiplier

class Divide(Button):
    divisor: int

    def __init__(self, d: str) -> None:
        super().__init__()

        self.divisor = int(d)

    def change_value(self, input: int) -> int:
        return input // self.divisor

class Replace(Button):
    from_digit: str
    to_digit: str

    def __init__(self, f: str, t: str) -> None:
        super().__init__()

        self.from_digit = f
        self.to_digit = t

    def change_value(self, input: int) -> int:
        result: str = ""
        for d in str(input):
            if d == self.from_digit:
                result += self.to_digit
            else:
                result += d
        return int(result)

def read_input():
    buttons: list[Button] = []
    with open("res/input.txt", "r", encoding="utf-8") as file:
        for button in file.readline().split(" "):
            match button:
                case "[bksp]":
                    buttons.append(Backspace())
                case "[oct]":
                    buttons.append(ToOctal())
                case _:
                    match = re.fullmatch(r"\[([0-9])\]", button)
                    if match != None:
                        buttons.append(Append(match.group(1)))
                    else:
                        match = re.fullmatch(r"\[\*([0-9])\]", button)
                        if match != None:
                            buttons.append(Multiply(match.group(1)))
                        else:
                            match = re.fullmatch(r"\[/([0-9])\]", button)
                            if match != None:
                                buttons.append(Divide(match.group(1)))
                            else:
                                match = re.fullmatch(r"\[([0-9])->([0-9])\]", button)
                                if match != None:
                                    buttons.append(Replace(match.group(1), match.group(2)))

    print(buttons)
    return(buttons)

def process_button_presses(curr_val: int, buttons: list[Button], results: set[int]):
    for button in buttons:
        next_val = button.change_value(curr_val)
        if len(str(next_val)) < 5 and next_val not in results:
            results.add(next_val)
            process_button_presses(next_val, buttons, results)

def main():
    buttons = read_input()
    results: set[int] = set()

    sys.setrecursionlimit(10000)
    print(sys.getrecursionlimit())

    process_button_presses(0, buttons, results)

    print(results)
    print(sum(results))

if __name__ == '__main__':
    main()
