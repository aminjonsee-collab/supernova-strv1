# Kirish: n va n ta son; chiqish: yig‘indi. O(N) vaqt va xotira.
def solve(a):
    tokens = iter('\n'.join(a).split())
    n = int(next(tokens))
    total = 0
    for _ in range(n):
        total += int(next(tokens))
    return str(total)

if __name__ == "__main__":
    import sys
    tokens = iter(sys.stdin.buffer.read().split())
    n = int(next(tokens))
    total = 0
    for _ in range(n):
        total += int(next(tokens))
    print(total)
