import sys
def main():
    if len(sys.argv) < 2:
        sys.exit("Too few command-line arguments")
    elif len(sys.argv) > 2:
        sys.exit("Too many command-line arguments")
    filename = sys.argv[1]

    if not filename.endswith(".py"):
        sys.exit("Not a Python file")
    with open(filename, "r") as file:
        lines = file.readlines()
        count = 0
        for line in lines:
            if line.strip() and not line.strip().startswith("#"):
                count += 1
        print(count)
       
if __name__ == "__main__":
    main()
