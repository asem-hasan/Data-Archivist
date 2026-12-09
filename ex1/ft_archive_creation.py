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
            print(f"---\n\n{content}\n\n---")
            file_with_read.close()
            print(f"File ’{sys.argv[1]}’ closed.\n")
            print("Transform data:")
            file_with_append = open(sys.argv[1], "w")
            i = 0
            while i < len(lines):
                lines[i] += "#\n"
                file_with_append.write(lines[i])
                i += 1
            file_with_append.close()
            file_with_read = open(sys.argv[1], "r")
            transform_content = file_with_read.read()
            print(f"---\n\n{transform_content}\n---")
            file_with_read.close()
            input_file = input("Enter new file name (or empty): ")
            if not input_file:
                print("Not saving data.")
            else:
                try:
                    new_file = open(input_file, "w")
                    new_file.write(transform_content)
                    print(f"Saving data to ’{input_file}’")
                    print(f"Data saved in file ’{input_file}’.")
                    new_file.close()
                except OSError as error:
                    print(f"Error opening file ’{new_file}’: {error}")
        except OSError as error:
            print(f"Error opening file ’{sys.argv[1]}’: {error}")
