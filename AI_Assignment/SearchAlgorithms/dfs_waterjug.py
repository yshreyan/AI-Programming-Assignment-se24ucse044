def dfs(state, goal, visited, path):

    if state in visited:
        return

    visited.add(state)
    path.append(state)

    if state == goal:
        print("DFS Solution Path:")
        print(path)
        return

    x, y = state

    next_states = [
        (4, y),
        (x, 3),
        (0, y),
        (x, 0),
        (x - min(x, 3 - y), y + min(x, 3 - y)),
        (x + min(y, 4 - x), y - min(y, 4 - x))
    ]

    for ns in next_states:
        dfs(ns, goal, visited, path)

start = (0,0)
goal = (2,0)

dfs(start, goal, set(), [])