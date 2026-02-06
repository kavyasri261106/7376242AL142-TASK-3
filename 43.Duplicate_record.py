n = int(input("Enter number of records: "))
records = []
for i in range(n):
    record_input = input(f"Enter record {i+1} as key:value pairs separated by space (e.g., id:1 name:A): ")
    record = {}
    for pair in record_input.split():
        key, value = pair.split(":")
        record[key] = value
    records.append(record)
seen = set()
duplicates = []
for record in records:
    record_tuple = tuple(sorted(record.items()))
    if record_tuple in seen:
        duplicates.append(record)
    else:
        seen.add(record_tuple)
if duplicates:
    print("\nDuplicate Records Found:")
    for dup in duplicates:
        print(dup)
else:
    print("\nNo duplicate records found.")
