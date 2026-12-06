with open("Day4.txt") as f:
    total_instruction = 0
    combined_str = ""
    for line in f:
        line = line.strip()
        combined_str += line
    
    combined_str = combined_str.rstrip('?')
    line = combined_str
    size = 1
    shortest_seq = ['?']
    
    i = 0
    while i < len(line):
        char = line[i]
        i+=1
        if char == '?':
            continue
        
        if shortest_seq[i % size] == '?':
            shortest_seq[i % size] = char
            
        if char != shortest_seq[i % size]:
            size+=1
            shortest_seq = size * ["?"]
            i = 0
    print(size)
            
                
        
                    
            