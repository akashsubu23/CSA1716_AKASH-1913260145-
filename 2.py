N = 8

def is_safe(queens, row, col):
    for r, c in enumerate(queens):
        if c == col or abs(c - col) == abs(r - row):
            return False
    return True

def solve(queens):                      
    row = len(queens)
    if row == N:
        return True
    for col in range(N):
        if is_safe(queens, row, col):
            queens.append(col)
            if solve(queens):
                return True
            queens.pop()
    return False

queens = []
if solve(queens):
    for col in queens:
        print(" ".join("Q" if c == col else "." for c in range(N)))
else:
    print("No solution")
