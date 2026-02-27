def count_words(filename):
    try:
        with open(filename, "r") as file:
            words = file.read().split()
            return len(words)
    except FileNotFoundError:
        return "File not found!"

if __name__ == "__main__":
    file = input("Enter filename: ")
    print("Total words:", count_words(file))
