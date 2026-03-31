import sys
import random

def main():
    name = sys.argv[1]
    file = open(name, 'r')
    for line in file:
        if random.random() < 0.01:
            print(line, end='')


if __name__ == "__main__":
    main()