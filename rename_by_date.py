import os, datetime
for f in os.listdir("."):
    if f.endswith(".log"):
        ts = datetime.datetime.fromtimestamp(os.path.getmtime(f))
        os.rename(f, f"{ts:%Y-%m-%d}_{f}")
