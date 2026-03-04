from collections import deque

def bfs(start, goal):

    visited = set()
    queue = deque([[start]])

    while queue:

        path = queue.popleft()
        state = path[-1]

        if state == goal:
            return path

        if state not in visited:

            visited.add(state)

            x, y = state

            next_states = [
                (4, y),         # fill jug1
                (x, 3),         # fill jug2
                (0, y),         # empty jug1
                (x, 0),         # empty jug2
                (x - min(x, 3 - y), y + min(x, 3 - y)),  # pour jug1 -> jug2
                (x + min(y, 4 - x), y - min(y, 4 - x))   # pour jug2 -> jug1
            ]

            for ns in next_states:
                new_path = list(path)
                new_path.append(ns)
                queue.append(new_path)

start = (0,0)
goal = (2,0)

print("BFS Solution Path:")
print(bfs(start,goal))