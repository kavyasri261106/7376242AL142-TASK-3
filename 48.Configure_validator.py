required_keys = set(input("Enter required keys separated by space: ").split())
config_input = input("Enter configuration as key:value pairs separated by space (e.g., host:localhost port:8080): ")
config = {}
for pair in config_input.split():
    key, value = pair.split(":")
    config[key] = value

config_keys = set(config.keys())

missing_keys = required_keys - config_keys
extra_keys = config_keys - required_keys

print("\nMissing Keys:", missing_keys)
print("Extra Keys:", extra_keys)
