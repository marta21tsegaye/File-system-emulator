
from core.filesystem import FileSystem


def main():
    fs = FileSystem()

    print("Welcome to File System Emulator!")
    print("Current directory:", fs.pwd())


if __name__ == "__main__":
    main()