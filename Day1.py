
with open("Day1.txt") as f:
    numbers_to_count = {}
    first_most = (1000, 1000)
    second_most = (1000, 1000)
    third_most = (1000, 1000)
    for line in f:
        if line in numbers_to_count:
            numbers_to_count[line]+=1
        else:
            numbers_to_count[line] = 1
    
    for key in numbers_to_count:
        value = numbers_to_count[key]
        if value < first_most[0]:
            third_most = second_most
            second_most = first_most
            first_most = (value, key)
        elif value < second_most[0]:
            third_most = second_most
            second_most = (value, key)
        elif value < third_most[0]:
            third_most = (value, key)
        
    print(first_most, second_most, third_most)
    print(318 * 372 * 374)
        