"""Your Houseplant Writes Your Performance Review — make.fun contest entry.

The plant has kept receipts, and most of them are apologies.
"""
import os
LINE = "Exceeds expectations at apologising to a plant; needs improvement in watering before the leaves file a formal complaint."
def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        open("/output/entry.txt", "w", encoding="utf-8").write(LINE)
    except OSError:
        pass
    print(LINE)
if __name__ == "__main__":
    main()
