import os

folder = "files"

os.makedirs(folder, exist_ok=True)

# create sample files
for i in range(5):
    with open(f"{folder}/file_{i}.txt", "w") as f:
        f.write("hello")

# rename files
for index, filename in enumerate(os.listdir(folder), start=1):
    old_path = os.path.join(folder, filename)
    new_path = os.path.join(folder, f"renamed_{index}.txt")
    os.rename(old_path, new_path)

print("Files created and renamed.")
