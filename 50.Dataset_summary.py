n = int(input("Enter number of rows: "))
dataset = []
for i in range(n):
    row_input = input(f"Enter row {i+1} as key:value pairs separated by space (e.g., dept:CS gender:M): ")
    row = {}
    for pair in row_input.split():
        key, value = pair.split(":")
        row[key] = value
    dataset.append(row)
summary = {"rows": len(dataset), "unique_values": {}}
if dataset:
    keys = dataset[0].keys()
    for key in keys:
        unique_vals = set(row[key] for row in dataset)
        summary["unique_values"][key] = len(unique_vals)
print("\nDataset Summary:")
print(summary)
