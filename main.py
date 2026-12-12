import os

ENTRY = "Dear friend, you didn't lose money, you bought the most expensive lesson in finance — frame the receipt and never pay tuition twice."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
