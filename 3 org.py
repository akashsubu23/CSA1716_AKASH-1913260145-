a = 4          # capacity of jug A
b = 3          # capacity of jug B
target = 2

queue = [[(0, 0)]]
visited = [(0, 0)]

while queue:
    path = queue.pop(0)
    x, y = path[-1]

    if x == target or y == target:
        print("(Jug A, Jug B)")
        for state in path:
            print(state)
        break

    p = min(x, b - y)    # pour A into B
    q = min(y, a - x)    # pour B into A

    for state in [(a, y), (x, b), (0, y), (x, 0), (x - p, y + p), (x + q, y - q)]:
        if state not in visited:
            visited.append(state)
            queue.append(path + [state])
