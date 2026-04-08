#!/usr/bin/env python3
"""
🧮 Simple Python Calculator
A clean, interactive console calculator with error handling.
"""


def display_banner():
    """Display welcome banner."""
    print("=" * 45)
    print("         🧮  PYTHON CALCULATOR  🧮")
    print("=" * 45)
    print("  Operations: +  -  *  /  **  %")
    print("  Type 'help' for usage, 'quit' to exit")
    print("=" * 45)


def display_help():
    """Display help information."""
    print("\n📖 Supported Operations:")
    print("  +   Addition         (e.g. 5 + 3)")
    print("  -   Subtraction      (e.g. 9 - 4)")
    print("  *   Multiplication   (e.g. 6 * 7)")
    print("  /   Division         (e.g. 10 / 2)")
    print("  **  Power/Exponent   (e.g. 2 ** 8)")
    print("  %   Modulo           (e.g. 17 % 5)")
    print("\n💡 Usage: Enter expression like: 5 + 3")
    print("   Or step-by-step: enter first number,")
    print("   operator, then second number.\n")


def get_number(prompt: str) -> float:
    """Prompt user for a number with validation."""
    while True:
        value = input(prompt).strip()
        if value.lower() == "quit":
            raise SystemExit
        try:
            return float(value)
        except ValueError:
            print(f"  ❌ '{value}' is not a valid number. Try again.")


def get_operator() -> str:
    """Prompt user for an operator with validation."""
    valid_ops = {"+", "-", "*", "/", "**", "%"}
    while True:
        op = input("  Enter operator (+, -, *, /, **, %): ").strip()
        if op.lower() == "quit":
            raise SystemExit
        if op in valid_ops:
            return op
        print(f"  ❌ '{op}' is not a valid operator. Try again.")


def calculate(a: float, op: str, b: float) -> float:
    """Perform the calculation and return result."""
    if op == "+":
        return a + b
    elif op == "-":
        return a - b
    elif op == "*":
        return a * b
    elif op == "/":
        if b == 0:
            raise ZeroDivisionError("Cannot divide by zero!")
        return a / b
    elif op == "**":
        return a ** b
    elif op == "%":
        if b == 0:
            raise ZeroDivisionError("Cannot use modulo with zero!")
        return a % b
    else:
        raise ValueError(f"Unknown operator: {op}")


def parse_expression(expr: str):
    """Try to parse a full inline expression like '5 + 3'."""
    # Support two-argument operators including **
    import re
    pattern = r"^\s*(-?\d+\.?\d*)\s*(\*\*|[+\-*/%])\s*(-?\d+\.?\d*)\s*$"
    match = re.match(pattern, expr)
    if match:
        a = float(match.group(1))
        op = match.group(2)
        b = float(match.group(3))
        return a, op, b
    return None


def format_result(result: float) -> str:
    """Format result: show as int if whole number, else float."""
    if result == int(result):
        return str(int(result))
    return f"{result:.10g}"


def main():
    display_banner()
    history = []

    while True:
        print()
        raw = input("  🔢 Enter expression or first number: ").strip()

        if not raw:
            continue

        if raw.lower() == "quit":
            print("\n  👋 Thanks for using Python Calculator! Goodbye!\n")
            break

        if raw.lower() == "help":
            display_help()
            continue

        if raw.lower() == "history":
            if not history:
                print("  📋 No calculations yet.")
            else:
                print("\n  📋 Calculation History:")
                for i, entry in enumerate(history[-10:], 1):
                    print(f"     {i}. {entry}")
            continue

        if raw.lower() == "clear":
            history.clear()
            print("  🗑️  History cleared.")
            continue

        try:
            # Try inline expression first
            parsed = parse_expression(raw)
            if parsed:
                a, op, b = parsed
            else:
                try:
                    a = float(raw)
                except ValueError:
                    print(f"  ❌ '{raw}' is not a valid number or expression.")
                    continue
                op = get_operator()
                b = get_number("  Enter second number: ")

            result = calculate(a, op, b)
            result_str = format_result(result)
            a_str = format_result(a)
            b_str = format_result(b)

            expression = f"{a_str} {op} {b_str} = {result_str}"
            history.append(expression)

            print(f"\n  ✅ Result: {expression}\n")
            print("  " + "-" * 40)

        except ZeroDivisionError as e:
            print(f"\n  ❌ Math Error: {e}\n")
        except SystemExit:
            print("\n  👋 Thanks for using Python Calculator! Goodbye!\n")
            break
        except KeyboardInterrupt:
            print("\n\n  👋 Thanks for using Python Calculator! Goodbye!\n")
            break
        except Exception as e:
            print(f"\n  ❌ Unexpected error: {e}\n")


if __name__ == "__main__":
    main()
