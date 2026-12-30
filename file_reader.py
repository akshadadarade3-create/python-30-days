# with open("large_dataset.txt","r") as file:
#     content = file.read()
# print(content)

def read_file(filename):
    with open(filename, "r") as file:
        for line in file:
            yield line.rstrip("\n")
def main():
    filename = input("Enter file name: ")
    try:
        for line_number, line in enumerate(read_file(filename), start=1):
            print(f"{line_number}: {line}")
    except FileNotFoundError:
        print("File not found. Please check the file name.")
if __name__ == "__main__":
    main()

