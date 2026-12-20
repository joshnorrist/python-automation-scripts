import os
for i, f in enumerate(os.listdir(".")):
    if f.endswith(".txt"):
        os.rename(f, f"file_{i}.txt")
