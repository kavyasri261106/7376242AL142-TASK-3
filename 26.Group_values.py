marks = list(map(int, input("Enter marks separated by space: ").split()))
categories = {
    "<50": 0,
    "50-74": 0,
    ">=75": 0
}
for mark in marks:
    if mark < 50:
        categories["<50"] += 1
    elif 50 <= mark <= 74:
        categories["50-74"] += 1
    else:
        categories[">=75"] += 1

print("Grouped Marks:", categories)
