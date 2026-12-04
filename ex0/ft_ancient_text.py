import sys

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(f"Usage: {sys.argv[0]} <file>")
    else:
        print("=== Cyber Archives Recovery ===")
        print(f"Accessing file ’{sys.argv[1]}’")
        try:
            file = open(sys.argv[1], "r")
            print(f"---\n\n{file.read()}\n\n---")
            file.close()
            print(f"File ’{sys.argv[1]}’ closed.")
        except OSError as error:
            print(f"Error opening file ’{sys.argv[1]}’: {error}")
