import os

ENTRY = "I followed fake it till you make it and bought gear before clients, then spent months paying for tools nobody hired me to use."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
