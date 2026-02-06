num = input()
digits = set(num)
missing = [str(i) for i in range(10) if str(i) not in digits]
print(missing)
