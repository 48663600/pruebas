from app.calculator import Calculator
from app.string_utils import reverse_string

def main():
    calc = Calculator()
    print(f"2 + 3 = {calc.add(2, 3)}")
    print(f"Reverse of 'hello': {reverse_string('hello')}")

if __name__ == "__main__":
    main()