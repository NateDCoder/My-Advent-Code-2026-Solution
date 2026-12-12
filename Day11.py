operations = []
with open("Day11.txt") as f:
    for line in f:
        instruction_raw = (line.strip("\n")).split(" ")
        instruction = {}
        if instruction_raw[2] == "acc":
            instruction["type"] = "add"
            instruction["numberAdd"] = int(instruction_raw[4])
        else:
            instruction["type"] = "sub"
            instruction["numberAdd"] = int(instruction_raw[2])

        if len(instruction_raw) > 5:
            if instruction_raw[7] == ">":
                instruction["comparision"] = "greater"
            elif instruction_raw[7] == "<":
                instruction["comparision"] = "less"
            instruction["comparisionNumber"] = int(instruction_raw[8])
        operations.append(instruction)

def binary_search(number_ranges, x):
    low = 0
    high = len(number_ranges) - 1
    if low == high:
        return {"in": low}
    while low <= high:
        mid = low + (high - low) // 2

        if number_ranges[mid]["start"] <= x <= number_ranges[mid]["end"]:
            return {"in": mid}

        if x < number_ranges[mid]["start"]:
            high = mid - 1
        elif x > number_ranges[mid]["end"]:
            low = mid + 1
        else:
            print("Something broke")
            print(number_ranges, x)
            quit()

    if low == high:
        print(low, high)
        print("Low == High?")
        quit()
        return {"bewteen": low}
    print("Bewteen", high, low)
    return {"bewteen": [high, low]}


def add_to_ranges(number_ranges, number):
    new_ranges = []

    for number_range in number_ranges:
        new_ranges.append(
            {
                "intersects": number_range["intersects"],
                "start": number_range["start"] + number,
                "end": number_range["end"] + number
            }
        )
    return new_ranges


def sub_to_ranges(number_ranges, number):
    new_ranges = []

    for number_range in number_ranges:
        new_ranges.append(
            {
                "intersects": number_range["intersects"],
                "start": -number_range["end"] + number,
                "end": -number_range["start"] + number
            }
        )
    return new_ranges[::-1]

def split(number_ranges, index, number, is_less):
    new_ranges = []
    for i, number_range in enumerate(number_ranges):
        if i == index:
            if number_range["start"] == number_range["end"]:
                new_ranges.append(number_range)
                continue
            if number_range["start"] == number and is_less:
                new_ranges.append(
                    {
                        "intersects": number_range["intersects"],
                        "start": number,
                        "end": number
                    }
                )
                new_ranges.append(
                    {
                        "intersects": number_range["intersects"],
                        "start": number_range["start"] + 1,
                        "end": number_range["end"]
                    }
                )
                continue
            if number_range["end"] == number and not is_less:
                new_ranges.append(
                    {
                        "intersects": number_range["intersects"],
                        "start": number_range["start"],
                        "end": number_range["end"] - 1
                    }
                )
                new_ranges.append(
                    {
                        "intersects": number_range["intersects"],
                        "start": number,
                        "end": number
                    }
                )
                
                continue
            
            if is_less:
                new_ranges.append(
                    {
                        "intersects": number_range["intersects"],
                        "start": number_range["start"],
                        "end": number - 1
                    }
                )
                new_ranges.append(
                    {
                        "intersects": number_range["intersects"],
                        "start": number,
                        "end": number_range["end"]
                    }
                )
            else:
                new_ranges.append(
                    {
                        "intersects": number_range["intersects"],
                        "start": number_range["start"],
                        "end": number
                    }
                )
                new_ranges.append(
                    {
                        "intersects": number_range["intersects"],
                        "start": number + 1,
                        "end": number_range["end"]
                    }
                )
                
        else:
            new_ranges.append(number_range)
    return new_ranges

# Had claude clean up this merge function
def merge(number_ranges):
    ranges = sorted(number_ranges, key=lambda r: r["start"])

    # Every point where the set of covering ranges can change
    boundaries = sorted(
        {r["start"] for r in ranges} | {r["end"] + 1 for r in ranges}
    )

    result = []
    active = []
    next_i = 0

    for start, next_start in zip(boundaries, boundaries[1:]):
        # Add ranges that have begun
        while next_i < len(ranges) and ranges[next_i]["start"] <= start:
            active.append(ranges[next_i])
            next_i += 1

        # Drop ranges that have finished
        active = [r for r in active if r["end"] >= start]

        if not active:
            continue  # gap between ranges

        intersects = active[0]["intersects"]
        for r in active[1:]:
            intersects = intersects + r["intersects"]
        if isinstance(intersects, list):
            intersects = sorted(intersects)  # so order doesn't affect equality

        end = next_start - 1

        # Merge with the previous piece if adjacent and identical
        if (result
                and result[-1]["end"] + 1 == start
                and result[-1]["intersects"] == intersects):
            result[-1]["end"] = end
        else:
            result.append({"intersects": intersects, "start": start, "end": end})

    return result
         
operations_visited = 0
number_ranges = [{"intersects": 1, "start": float("-inf"), "end": float("inf")}]
for operation in operations:
    if "comparision" in operation:
        if operation["comparision"] == "less":
            split_value = binary_search(number_ranges, operation["comparisionNumber"])
            index_end = -1
            if "in" in split_value:
                number_ranges = split(number_ranges, split_value['in'], operation["comparisionNumber"], True)
                split_value = binary_search(number_ranges, operation["comparisionNumber"])
                index_end = split_value['in']
            else:
                index_end = split_value['bewteen'][1]
            if operation["type"] == "add":
                number_ranges[0: index_end] = add_to_ranges(number_ranges[0: index_end], operation["numberAdd"])
            elif operation["type"] == "sub":
                number_ranges[0: index_end] = sub_to_ranges(number_ranges[0: index_end], operation["numberAdd"])
                
            number_ranges = merge(number_ranges)
        elif operation["comparision"] == "greater":
            split_value = binary_search(number_ranges, operation["comparisionNumber"])
            index_start = -1
            if "in" in split_value:
                number_ranges = split(number_ranges, split_value['in'], operation["comparisionNumber"], False)
                split_value = binary_search(number_ranges, operation["comparisionNumber"])
                index_start = split_value['in'] + 1
            else:
                index_start = split_value['bewteen'][1]
        
            
            if operation["type"] == "add":
                number_ranges[index_start:] = add_to_ranges(number_ranges[index_start:], operation["numberAdd"])
            elif operation["type"] == "sub":
                number_ranges[index_start:] = sub_to_ranges(number_ranges[index_start:], operation["numberAdd"])
            number_ranges = merge(number_ranges)
    else:
        if operation["type"] == "add":
            number_ranges = add_to_ranges(number_ranges, operation["numberAdd"])
        elif operation["type"] == "sub":
            number_ranges = sub_to_ranges(number_ranges, operation["numberAdd"])
        else:
            print("Unkown Type")
            print(operation)
            quit()
    operations_visited+=1
    print(operations_visited)
    # print(len(number_ranges))
        
print(number_ranges)