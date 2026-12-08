import math
seed = ""
start = ""
length = ""
with open("Day8.txt") as f:
    lines = f.readlines()
    seed = lines[0].strip('\n').split(' ')[1]
    start = int(lines[1].strip('\n').split(' ')[2])
    length = int(lines[2].strip('\n').split(' ')[2])
print(seed, start, length)

# password = seed
# step = 0

# while(len(password) < start + length + 1):
#     password += password[step: (2*step+1)][::-1]
#     step+=1
# print(seed, start, length)


def triangle_n(n):
    return 0.5 * (n * (n+1))

def letter_at_n(n, seed):
    if n < len(seed):
        return seed[int(n)]
    n -= len(seed)
    step = int(-0.5 + 0.5 * math.sqrt(1 + 8 * n))
    iteration =  n - triangle_n(step)
    
    return letter_at_n(step + step - iteration, seed)

# print(password)
# print(len(seed))
# for i in range(len(password)):
#     if letter_at_n(i, seed) != password[i]:
#         print(i, letter_at_n(i, seed), password[i])
answer = ""
for i in range(length):
    answer+= letter_at_n(start+i -1, seed)
print(answer)
    # print(len(password))
# for i in range(len(password)):
#     if password[i] == 'b':
#         print(i)

    