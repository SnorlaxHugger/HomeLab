from pathlib import Path

file = Path("/data/count.txt")
file.parent.mkdir(exist_ok=True)

count = int(file.read_text()) if file.exists() else 0
count = count + 1
file.write_text(str(count))

print("I have run", count, "times")
