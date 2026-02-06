n = int(input())
pairs = []
for _ in range(n):
    a, b = map(int, input().split())
    pair = tuple(sorted((a, b)))
    if pair not in pairs:
        pairs.append(pair)
print(pairs)
