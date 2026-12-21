def get_positive_number(prompt):
    while True:
        try:
            val = float(input(prompt))
            if val > 0:
                return val
            print("Error: Value must be greater than 0. Try again.")
        except ValueError:
            print("Error: Please enter a valid number.")

# 1. Ask for inputs
num_files = int(get_positive_number("Enter number of files: "))
total_mb = 0.0

# 2. Loop to add file sizes and reject <= 0
for i in range(1, num_files + 1):
    file_size = get_positive_number(f"Enter size of file {i} (in MB): ")
    total_mb += file_size

storage_gb = get_positive_number("Enter available storage (in GB): ")
speed_mbps = get_positive_number("Enter transfer speed (in Mbps): ")

# 3. Calculate total size and estimated time
available_mb = storage_gb * 1024
time_seconds = (total_mb * 8) / speed_mbps

print("\n--- Backup Summary ---")
print(f"Total Backup Size: {total_mb:.2f} MB")
print(f"Available Storage: {available_mb:.2f} MB")
print(f"Estimated Time: {time_seconds:.2f} seconds")

# 4. Check if backup fits + Custom Feature (Low-space warning)
if total_mb <= available_mb:
    print("Result: Backup FITS in the available storage.")
    remaining_mb = available_mb - total_mb
    if remaining_mb < (available_mb * 0.10):
        print("Warning: Low space! Less than 10% storage will remain after backup.")
else:
    print("Result: Backup DOES NOT FIT. Free up space first.")
