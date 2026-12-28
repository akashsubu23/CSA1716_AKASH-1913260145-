def is_valid(m, c):
    if m < 0 or m > 3 or c < 0 or c > 3:
        return False
    if m > 0 and c > m:              # left bank
        return False
    if m < 3 and (3 - c) > (3 - m):  # right bank
        return False
    return True

start = (3, 3, 1)    # missionaries, cannibals, boat (on left bank)
goal = (0, 0, 0)
moves = [(1, 0), (2, 0), (0, 1), (0, 2), (1, 1)]

queue = [[start]]
visited = [start]

while queue:
    path = queue.pop(0)
    m, c, boat = path[-1]

    if path[-1] == goal:
        for state in path:
            print("Left bank (M, C): " + str(state[:2]) +
                  "   Right bank (M, C): " + str((3 - state[0], 3 - state[1])))
        break

    for dm, dc in moves:
        if boat == 1:
            new = (m - dm, c - dc, 0)
        else:
            new = (m + dm, c + dc, 1)
        if is_valid(new[0], new[1]) and new not in visited:
            visited.append(new)
            queue.append(path + [new])
