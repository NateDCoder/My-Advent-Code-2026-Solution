print(len("roygbvr"))
ordering = "roygbv"



with open("Day2.txt") as f:
    prevLetter = 'r'
    
    
    for line in f:
        count = [0] * 6
        for char in line:
            try:
                count[ordering.index(char)] += 1
            except Exception:
                continue
        line = ""
        for i in range(len(ordering)):
            line += ordering[-i] * count[-i]
        print(line)
        total_distance = 0
        for char in line:
            try:
                prev_index = ordering.index(prevLetter)
                current_index = ordering.index(char)
                
                travel = current_index - prev_index - 1
                
                if travel < 0:
                    travel = 7+travel
                else:
                    travel += 1
                total_distance += travel
                prevLetter = char
                
            except Exception:
                continue
        print(total_distance) 
        break