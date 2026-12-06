from itertools import product
line = ""
with open("Day5.txt") as f:
    
    for l in f:
        line = l
        break
    
#Remove the brackets
line = line.replace("[", "")
line = line.replace("]", "")
commands = line.split(" ")


def apply_operation(current_number, operation):
    if operation[0] == '*':
        current_number *= int(operation.replace('*', ""))
    elif operation[0] == '/':
        current_number //= int(operation.replace('/', ""))
    elif operation == 'oct':
        current_number = int(oct(current_number)[2:])
    elif operation == "bksp":
        current_number //= 10
    elif len(operation) > 1 and operation[1] == '-':
        current_number = int(str(current_number).replace(operation[0], operation[3]))
    else:
        current_number = (current_number * 10) + int(operation[0])

    return current_number
 
print(commands)

perms = []
for r in range(1, 4):  # r = 1, 2, 3
    for p in list(product(commands, repeat=r)):
        perms.append(p)
seen_numbers = set()
# Print them
for p in perms:
    current_number = 0
    
    for operation in p:
        current_number = apply_operation(current_number, operation)
    seen_numbers.add(current_number)


while True:
    changed = False
    for operation in commands:
        for number in list(seen_numbers):
            new_number = apply_operation(number, operation)
            if new_number >= 10000:
                continue
            if new_number not in seen_numbers:
                seen_numbers.add(new_number)
                changed = True
                break  # Restart from the beginning

    if not changed:
        break
print(seen_numbers)
total_sum = 0
for num in seen_numbers:
    total_sum += num
print(total_sum)
