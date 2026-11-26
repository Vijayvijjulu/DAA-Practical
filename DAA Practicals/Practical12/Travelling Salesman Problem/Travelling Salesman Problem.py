def tsp(graph, visited, curr_pos, count, cost, n):
    global min_cost

    if count == n and graph[curr_pos][0] != 0:
        total_cost = cost + graph[curr_pos][0]
        min_cost = min(min_cost, total_cost)
        return

    for i in range(n):
        if not visited[i] and graph[curr_pos][i] != 0:
            visited[i] = True

            tsp(graph, visited, i, count + 1,
                cost + graph[curr_pos][i], n)

            visited[i] = False


# Main program
graph = [
    [0, 10, 15, 20],
    [10, 0, 35, 25],
    [15, 35, 0, 30],
    [20, 25, 30, 0]
]

n = len(graph)
visited = [False] * n
visited[0] = True

min_cost = float('inf')

tsp(graph, visited, 0, 1, 0, n)

print("Minimum Traveling Cost:", min_cost)