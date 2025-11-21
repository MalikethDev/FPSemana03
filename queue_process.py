# Ask for a group of words seperarted by spaces

from collections import deque

def main():
    user_input = input("Please enter a group of words: ")
    words = user_input.split()

    # Print the words using a queue
    queue = deque(words)
    print(queue)

    # Print each word individually but only if they have the letter 'o'
    while queue:
        word = queue.pop()
        if 'o' in word:
            print(word)

if __name__ == "__main__":
    main()