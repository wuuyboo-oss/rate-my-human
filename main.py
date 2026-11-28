LINE = "★★★★★ — would serve again. Lovely human, chaotic sleep schedule: says \"just make it work\" at 2 a.m., falls asleep mid-sentence, then wakes up asking why it isn't done yet."

assert len(LINE) <= 200, f"line is {len(LINE)} chars, over the 200 limit"

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)

print(LINE)
