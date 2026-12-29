# DFS Agent: Collect Rewards in a Graph

graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': [],
    'F': []
}

rewards = {
    'A': 5,
    'B': 10,
    'C': 15,
    'D': 20,
    'E': 5,
    'F': 10
}

def dfs(start):
    visited = set()
    stack = [start]
    total_reward = 0

    while stack:
        node = stack.pop()

        if node not in visited:
            visited.add(node)
            total_reward += rewards[node]
            print(f"Visited {node}: collected {rewards[node]} points")

            stack.extend(reversed(graph[node]))

    return total_reward


total = dfs('A')
print("Total reward collected:", total)
