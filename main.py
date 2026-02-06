def dfs(matrix, node):
    # Create list of connected nodes to return (passed node is the first)
    nodes_list = [node]
    # Create a list to check the visited nodes (all nodes unvisited)
    marked_as_visited = [False]*len(matrix)
    # Add the starting node to the stack list
    stack = [node]
    # while stack is not empty
    while len(stack) > 0:
        # remove the first element from the stack and start processing 
        node_to_check = stack.pop()
        # if node_to_check is not processed or accessed yet
        if not marked_as_visited[node_to_check]:
            # mark node_to_check as visited or processed or accessed
            marked_as_visited[node_to_check]= True
            # check all possible unvisited conections of actual node (node_to_check) 
            for new_node in range(len(matrix)):
                # if new_node has not been visited and has a connection with actual node (node_to_check) 
                if not marked_as_visited[new_node] and matrix[node_to_check][new_node]:
                    # add new_node to the stack
                    stack.append(new_node)
                    # add new_node to list of connected nodes to return
                    nodes_list.append(new_node)
    # Return list of connected nodes.
    return nodes_list


if __name__ == '__main__':
    print(dfs([[0, 1, 0, 0], [1, 0, 0, 0], [0, 0, 0, 1], [0, 0, 1, 0]], 3))
    print(dfs([[0, 1, 0, 0], [1, 0, 1, 0], [0, 1, 0, 1], [0, 0, 1, 0]], 1))