def get_third(items):
    return items[2]

def get_first_and_last(items):
    return items[0], items[-1]

def get_middle_character(text):
    middle = len(text) // 2
    return text[middle]

def pop_last_two(stack):
    a = stack.pop()
    b = stack.pop()
    return a, b

def get_element(matrix, row, col):
    return matrix[row][col]

if __name__ == "__main__":
    print(get_third([1, 2]))
    print(get_first_and_last([]))
    print(get_middle_character(""))
