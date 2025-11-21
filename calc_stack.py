# Ask user for int numbers separated by spaces

from collections import deque

def main():
    user_input = input("Enter int numbers: ")
    numbers = map(int, user_input.split())
    
    # Print the numbers using a stack
    stack = deque(numbers)
    print(stack)

    # Print the elements elevated to the power of 2
    while stack:
        num = stack.pop()
        print(num * 2)

if __name__ == "__main__":
    main()