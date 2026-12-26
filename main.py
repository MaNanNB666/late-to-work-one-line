LINE = "I wasn't late; my alarm clock and I are in couples therapy, and today it chose silence."

assert 1 <= len(LINE) <= 140, len(LINE)
print(LINE)
try:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
except OSError:
    pass
