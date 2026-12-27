import time, os
seen = set(os.listdir("."))
while True:
    current = set(os.listdir("."))
    for f in current - seen:
        print("New file:", f)
    seen = current
    time.sleep(2)
