

GOAL = "123456780"                     

def neighbours(state):
    i = state.index("0")
    r, c = divmod(i, 3)
    for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        nr, nc = r + dr, c + dc
        if 0 <= nr < 3 and 0 <= nc < 3:
            j = nr * 3 + nc
            s = list(state)
            s[i], s[j] = s[j], s[i]
            yield "".join(s)

def solve(start):                       
    queue = deque([[start]])
    visited = {start}
    while queue:
        path = queue.popleft()
        if path[-1] == GOAL:
            return path
        for nxt in neighbours(path[-1]):
            if nxt not in visited:
                visited.add(nxt)
                queue.append(path + [nxt])
    return None

path = solve("123405786")
if path:
    for step, state in enumerate(path):
        print("Step", step)
        for i in range(0, 9, 3):
            print(" ".join(state[i:i+3]))
        print("")
else:
    print("No solution")
