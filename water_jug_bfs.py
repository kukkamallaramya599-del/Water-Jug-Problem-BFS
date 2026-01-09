from collections import deque

# Capacities of the jugs
CAPACITY_A = 4
CAPACITY_B = 3

# BFS function
def water_jug_bfs():
    initial_state = (0, 0)
    queue = deque([(initial_state, [])])
    visited = set()

    while queue:
        (a, b), path = queue.popleft()

        if (a, b) in visited:
            continue

        visited.add((a, b))
        path = path + [(a, b)]

        # Goal check
        if a == 2:
            return path

        # All possible operations
        next_states = [
            (CAPACITY_A, b),  # Fill Jug A
            (a, CAPACITY_B),  # Fill Jug B
            (0, b),           # Empty Jug A
            (a, 0),           # Empty Jug B
            # Pour A -> B
            (a - min(a, CAPACITY_B - b), b + min(a, CAPACITY_B - b)),
            # Pour B -> A
            (a + min(b, CAPACITY_A - a), b - min(b, CAPACITY_A - a))
        ]

        for state in next_states:
            if state not in visited:
                queue.append((state, path))

    return None

# Run the program
solution = water_jug_bfs()

print("Solution Steps:")
for step in solution:
    print(step)

