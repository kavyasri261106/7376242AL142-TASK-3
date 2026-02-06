n = int(input("Enter number of records: "))
records = []
for i in range(n):
    record_input = input(f"Enter record {i+1} as key:value pairs separated by space (e.g., id:1 name:A): ")
    record = {}
    for pair in record_input.split():
        key, value = pair.split(":")
        record[key] = value
    records.append(record)
key_set = set(records[0].keys())
consistent = all(set(record.keys()) == key_set for record in records)

if consistent:
    print("All records have the same set of keys.")
else:
    print("Records do not have the same set of keys.")
