import numpy as np
class Graph:
    def __init__(self):
        self.nodes = {}
    def add_connection(self, node1, node2):
        if node1 in self.nodes:
            self.nodes[node1].add(node2)
        else:
            self.nodes[node1] = {node2}
        
        if node2 in self.nodes:
            self.nodes[node2].add(node1)
        else:
            self.nodes[node2] = {node1}   
    def get_connections(self, node):
        if node in self.nodes:
            return self.nodes[node]
        return set()
            
    def remove_node(self, node):
        if node in self.nodes:
            for connection in self.nodes[node]:
                self.nodes[connection].remove(node)
            del self.nodes[node]
    def get_nodes_of_size_n(self, n):
        nodes_of_size_n = []
        for node in self.nodes:
            if len(self.nodes[node]) == n:
                nodes_of_size_n.append(node)
        return nodes_of_size_n
    def print(self):
        for key in self.nodes:
            print(key, self.nodes[key])
    def size(self):
        return len(self.nodes)

connections_top = {}  
with open("Day6.txt") as f:
    for line in f:
        input, output = line.split('-')
        output = output.rstrip()
        outputs = set(output.split(','))
        if input in connections_top:
            connections_top[input] = connections_top[input] | outputs
        else:
            connections_top[input] = outputs
graph = Graph()
for connection in connections_top:
    for output in connections_top[connection]:
        graph.add_connection(connection, output)
print(graph.size())       
# while graph.size() > 1:
#     nodes_to_remove = []
#     nodes_to_remove += graph.get_nodes_of_size_n(2) # corners
#     nodes_to_remove += graph.get_nodes_of_size_n(3) # edges
#     test = set(nodes_to_remove)
#     if '1' in test or '2' in test or '3' in test or '2026' in test:
#         break
#     for node in nodes_to_remove:
#         graph.remove_node(node)



constructed_grid = np.zeros((41, 41), dtype=int)

corners = set(graph.get_nodes_of_size_n(2))
edges = set(graph.get_nodes_of_size_n(3))
print(corners)

constructed_grid[0][0] = 431


for i in range(len(constructed_grid) - 1):
    # Construct Top row
    connections_top = graph.get_connections(str(constructed_grid[0][i]))
    for connection in connections_top:
        if connection in edges:
            constructed_grid[0][i + 1] = int(connection)
            edges.remove(connection)
            break
        if connection in corners:
            constructed_grid[0][i + 1] = int(connection)
            corners.remove(connection)
            break
    # Construct Bottom row
    connections_left = graph.get_connections(str(constructed_grid[i][0]))
    if i == 0:
        graph.remove_node(str(431))
    for connection in connections_left:
        if connection in edges:
            constructed_grid[i+1][0] = int(connection)
            edges.remove(connection)
            break
        if connection in corners:
            constructed_grid[i + 1][0] = int(connection)
            corners.remove(connection)
            break

for i in range(1, 41):
    for j in range(1, 41):
        top = constructed_grid[i-1][j]
        left = constructed_grid[i][j-1]
        graph.remove_node(str(constructed_grid[i-1][j-1]))
        for conection1 in graph.get_connections(str(top)):
            for conection2 in graph.get_connections(str(left)):
                if conection1 == conection2:
                    constructed_grid[i][j] = int(conection1)
def print_array(array):
    width = 4

    # Print column headers
    print("     " + " ".join(f"{i:{width}}" for i in range(array.shape[1])))
    print("    " + "-" * ((width + 1) * array.shape[1]))

    # Print each row
    for i, row in enumerate(array):
        print(f"{i:2} | " + " ".join(f"{val:{width}}" for val in row))
print_array(constructed_grid)
# graph.print()


 