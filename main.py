import os

# The clock confesses first, then lets the timestamps do the accusing.
# Deferring to a braver next minute makes its cowardice the punchline.
# One line, 110 characters, inside the 160 character gate.
ENTRY = "I hit snooze on myself at 7:00, then watched 7:01 become 8:47, hoping the next minute would be braver than me."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(len(ENTRY))

if __name__ == "__main__":
    main()
