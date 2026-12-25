import os, time
folder = os.path.expanduser("~/Downloads")
for f in os.listdir(folder):
    path = os.path.join(folder, f)
    if os.path.isfile(path) and time.time() - os.path.getmtime(path) > 30 * 86400:
        os.remove(path)
        print("Removed", f)
