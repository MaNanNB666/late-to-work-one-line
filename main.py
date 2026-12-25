LINE = "I left early, then spent twenty minutes freeing my shoelace from a neighbour's escaped parrot, who refused to sign my excuse note."

print(LINE)
try:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
except OSError:
    pass
