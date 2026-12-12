
import re
import sys

def convert_to_desmos(text):
    acc = "x"
    functions = []
    counter = 1

    # Process each line
    for line in text.splitlines():
        line = line.strip()

        if not line or not line.startswith("acc"):
            continue

        # Parse: acc = expression [if condition]
        match = re.match(
            r"acc\s*=\s*(.*?)\s*(?:if\s+(.*))?$",
            line
        )

        if not match:
            continue

        expression, condition = match.groups()

        # Replace acc with the previous expression
        expression = expression.replace("acc", acc)

        if condition:
            condition = condition.replace("acc", acc)

            # Conditional expression
            expression = f"{{{condition}:{expression},{acc}}}"

        # Create next function
        function_name = f"f_{{{counter}}}"
        function = (
            f"{function_name}\\left(x\\right)="
            f"{expression}"
        )

        functions.append(function)

        # Update accumulator reference
        acc = f"f_{{{counter}}}\\left(x\\right)"
        counter += 1

    return "\n".join(functions)


if __name__ == "__main__":
    input_file = sys.argv[1] if len(sys.argv) > 1 else "Day11.txt"

    with open(input_file, "r") as file:
        source = file.read()

    result = convert_to_desmos(source)

    with open("output.txt", "w") as file:
        file.write(result)

    print(result)
    print("\nSaved to output.txt")
