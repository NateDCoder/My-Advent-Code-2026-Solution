import numpy as np
from sympy import Matrix

variables = set()
instruction_map = []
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
            variables.add(instruction[-1])
        elif len(instruction) == 6:
            instruction_breakdown["type"] = "aver"
            instruction_breakdown["loc1"] = instruction[3]
            instruction_breakdown["loc2"] = instruction[5]
            variables.add(instruction[3])
            variables.add(instruction[5])
        variables.add(instruction[0])
        instruction_breakdown["input"] = instruction[0]
        instruction_map.append(instruction_breakdown)

print(len(variables))
var_to_index = {}
i = 0
for var in variables:
    var_to_index[var] = i
    i+=1

equations_x = []
equations_y = []
for instruction in instruction_map:
    row_x = np.zeros(len(variables) + 1)
    row_y = np.zeros(len(variables) + 1)
    if instruction["type"] == "loc":
        row_x[var_to_index[instruction["input"]]] = 1
        row_x[-1] = instruction["loc"].real
        
        row_y[var_to_index[instruction["input"]]] = 1
        row_y[-1] = instruction["loc"].imag
        
        
    if instruction["type"] == "rel":
        row_x[var_to_index[instruction["input"]]] = 1
        row_x[var_to_index[instruction["from"]]] = -1
        row_x[-1] = instruction["rel"].real
        
        row_y[var_to_index[instruction["input"]]] = 1
        row_y[var_to_index[instruction["from"]]] = -1
        row_y[-1] = instruction["rel"].imag
        
    if instruction["type"] == "aver":
        row_x[var_to_index[instruction["input"]]] = 1
        row_x[var_to_index[instruction["loc1"]]] = -0.5
        row_x[var_to_index[instruction["loc2"]]] = -0.5
        
        row_y[var_to_index[instruction["input"]]] = 1
        row_y[var_to_index[instruction["loc1"]]] = -0.5
        row_y[var_to_index[instruction["loc2"]]] = -0.5

    equations_x.append(row_x)
    equations_y.append(row_y)

AX = np.array(equations_x)
AY = np.array(equations_y)
print(AX.shape)
print("solving x's")
rref_matrix_x, pivots_x = Matrix(AX).rref()
print("solving y's")
rref_matrix_y, pivots_y = Matrix(AY).rref()


pivot_index_x = pivots_x.index(var_to_index["X"])
pivot_index_y = pivots_y.index(var_to_index["X"])

print(rref_matrix_x.row(pivot_index_x)[-1])
print(rref_matrix_y.row(pivot_index_y)[-1])
# print(rref_matrix_x.row(var_to_index["HB"]))
# print(rref_matrix_y.row(var_to_index["HB"]))
# print(np.array(rref_matrix).astype(float))
