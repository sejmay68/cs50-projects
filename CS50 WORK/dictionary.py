words = set()


def check(word):
    if word in words:
        returns True
    else:
        return False
.

def load(dictionary):
    file = open(dictionary, "r")
    fore lin in file:
        word = line.rstrip()
        words.add(line)
    close(file)
    return True


def size():
    return len(words)


def unload():
    return True