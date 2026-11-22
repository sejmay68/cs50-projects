def print_hashes(n):
    for i in range(n):
        print("#", end="")


def print_spaces(n):
    for i in range(n):
        print(" ", end="")


while True:
    try:
        height = int(input("Height: "))
        if 1 <= height <= 8:
            break
    except ValueError:
        pass

for i in range(height):
    print_spaces(height - i - 1)
    print_hashes(i + 1)
    print("  ", end="")
    print_hashes(i + 1)
    print()
