import sys

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(f"Usage: {sys.argv[0]} <file>")
    else:
        print("=== Cyber Archives Recovery & Preservation ===")
        print(f"Accessing file ’{sys.argv[1]}’")
        try:
            file_with_read = open(sys.argv[1], "r")
            content = file_with_read.read()
            lines = content.split("\n")
            print(f"---\n\n{content}---")
            file_with_read.close()
            print(f"File ’{sys.argv[1]}’ closed.")
            print("Transform data:")
            # file_with_append = open(sys.argv[1], "w")
            i = 0
            while i < len(lines):
                print(lines[i])
                i += 1
            # print(f"---\n\n{lines}\n\n---")
            # file_with_append.write("\n".join(lines))
            # file_with_append.close()
            # file_with_read = open(sys.argv[1], "r")
            # print(file_with_append.split("\n"))
            # file_with_append.write("#")
            # file_with_append.close()
            # file_with_read = open(sys.argv[1], "r")
            # print(f"---\n\n{file_with_read.read()}\n\n---")
            # file_with_read.close()
        except OSError as error:
            print(f"Error opening file ’{sys.argv[1]}’: {error}")
