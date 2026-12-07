instruction_map = {}
with open("Day7.txt") as f:
    for line in f:
        instruction = line.strip('\n').split(" ")
        instruction_breakdown = {}
        if len(instruction) == 4:
            instruction_breakdown["type"] = "loc"
            x, y = instruction[-1].split(',')
            instruction_breakdown["loc"] = complex(int(x), int(y))
        elif len(instruction) == 5:
            instruction_breakdown["type"] = "rel"
            x, y = instruction[2].split(',')
            instruction_breakdown["rel"] = complex(int(x), int(y))
            instruction_breakdown["from"] = instruction[-1]
        elif len(instruction) == 6:
            instruction_breakdown["type"] = "aver"
            instruction_breakdown["loc1"] = instruction[3]
            instruction_breakdown["loc2"] = instruction[5]
        instruction_map[instruction[0]] = instruction_breakdown

def get_location(vertex):
    if not (vertex in instruction_map):
        print("Unkown Vertex Error in parsing", vertex)
        quit()
    if instruction_map[vertex]["type"] == "loc":
        return instruction_map[vertex]["loc"]
    if instruction_map[vertex]["type"] == "rel":
        return (instruction_map[vertex]["rel"] + get_location(instruction_map[vertex]["from"]))
    if instruction_map[vertex]["type"] == "aver":
        return 0.5 * (get_location(instruction_map[vertex]["loc1"]) + get_location(instruction_map[vertex]["loc2"]))

print(get_location("SHOVEL"))



