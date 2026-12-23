import sys
from typing import Any

def main():
    with open(f"res/input.txt", "r", encoding="utf-8") as file:
        input_globals = {'acc': 2026}
        output_locals = {}

        for line in file:
            match line.strip().split(" if "):
                case [op]:
                    exec(op, input_globals, output_locals)
                    if output_locals.get("acc") != None:
                        input_globals["acc"] = output_locals["acc"]
                case [op, condition]:
                    exec("if " + condition + ": " + op, input_globals, output_locals)
                    if output_locals.get("acc") != None:
                        input_globals["acc"] = output_locals["acc"]

        print(output_locals)

if __name__ == "__main__":
    main()
